"""Shared projection check for similar views. Offline, no images.
Only textual annotations and model dimensions enter the fit.
Coordinates are measured locally on working previews, possibly cropped.
Conditional errors describe the fitted model only.
"""
import numpy as np
from scipy.optimize import least_squares


def project(c, world):
    x, y, z, yaw, up, roll, logf, cx, cy = c.T
    yaw, up, roll = map(np.radians, (yaw, up, roll))
    dx, dy, dz = (world - c[:, :3]).T
    X = dx * np.cos(yaw) - dy * np.sin(yaw)
    L = dx * np.sin(yaw) + dy * np.cos(yaw)
    Y = L * np.sin(up) - dz * np.cos(up)
    depth = L * np.cos(up) + dz * np.sin(up)
    f = np.exp(logf) / np.maximum(depth, 1.0)
    return np.c_[
        cx + f * (X * np.cos(roll) - Y * np.sin(roll)),
        cy + f * (X * np.sin(roll) + Y * np.cos(roll)),
    ]


def readings(s):
    out = {}
    for token in s.split():
        name, a = token.split(":")
        assert name not in out
        u, v, *scale = [float(q) if q != "_" else np.nan for q in a.split(",")]
        out[name] = (u, v, scale[0] if scale else 1.0)
    return out


def local(a, b, degrees):
    # direction of world x edge, measured CCW from east
    sn, cs = np.sin(np.radians(degrees)), np.cos(np.radians(degrees))

    def fn(x, y, z=0):
        return np.array([a + x * cs - y * sn, b + x * sn + y * cs, z])

    return fn


def fit(
    priors,
    model,
    views,
    *,
    changes={},
    level=1.0,
    noise=0.008,
    f=1.32,
    sf=0.36,
    h0=1.73,
    sh=1.05,
    xy=68,
    dc=0.061,
    roll=3.0,
    az=29.0,
    sp=12.0,
    pitch=10.0,
    omit=(),
    extra=None,
    loss="soft_l1",
    detail=0,
    show=True,
    steps=125,
    seed=None,
):
    p = {**priors, **changes}
    assert not set(changes) - set(priors)
    n = len(p)
    start = [a for a, b in p.values()]
    sig = [b * level for a, b in p.values()]
    ids = []
    labels = []
    uv = []
    sdev = []
    for i, (tag, w, h, x, y, yaw, marks, *overrides) in enumerate(views):
        spec = dict(
            h0=h0,
            sh=sh,
            xy=xy,
            dc=dc,
            roll=roll,
            sf=sf,
            f=f,
            pitch=pitch,
            sp=sp,
            az=az,
            noise=noise,
        )
        if overrides:
            spec.update(overrides[0])
        base = max(w, h)
        start.extend(
            [
                x,
                y,
                spec["h0"],
                yaw,
                spec["pitch"],
                spec.get("r0", 0.0),
                np.log(base * spec["f"]),
                spec.get("cx", w / 2),
                spec.get("cy", h / 2),
            ]
        )
        sig.extend(
            [
                spec.get("sx", spec["xy"]),
                spec.get("sy", spec["xy"]),
                spec["sh"],
                spec["az"],
                spec["sp"],
                spec["roll"],
                spec["sf"],
                spec.get("dx", spec["dc"]) * w,
                spec.get("dy", spec["dc"]) * h,
            ]
        )
        for name, (u, v, t) in readings(marks).items():
            if name in omit:
                continue
            ids.append(i)
            labels.append(name)
            uv.append((u, v))
            sdev.append(t * max(1.0, spec["noise"] * base))
    ids = np.array(ids)
    start = np.array(start)
    sig = np.array(sig)
    uv = np.array(uv)
    sdev = np.array(sdev)

    def world(b):
        return model(**dict(zip(p, b[:n])))

    def raw(b):
        pts = world(b)
        xyz = np.array([pts[name] for name in labels])
        cams = b[n:].reshape(-1, 9)
        R = project(cams[ids], xyz)
        return np.nan_to_num(R - uv)

    def residual(b):
        added = [] if extra is None else extra(b[:n], b[n:].reshape(-1, 9))
        return np.r_[(raw(b) / sdev[:, None]).ravel(), (b - start) / sig, added]

    def jac(b):
        e0 = (raw(b) / sdev[:, None]).ravel()
        out = np.zeros((len(e0), len(b)))
        step = 1e-5
        for j in range(n + 9):
            q = b.copy()
            if j < n:
                q[j] += step
            else:
                q[j::9] += step
            t = ((raw(q) / sdev[:, None]).ravel() - e0) / step
            if j < n:
                out[:, j] = t
            else:
                out[np.arange(len(t)), j + 9 * np.repeat(ids, 2)] = t
        mat = np.r_[out, np.diag(1 / sig)]
        if extra is None:
            return mat
        t = np.array(extra(b[:n], b[n:].reshape(-1, 9)))
        more = np.zeros((len(t), len(b)))
        # A camera-only extra can restrict differentiation to the final poses.
        first = len(b) - 9 * extra.last_cameras if hasattr(extra, "last_cameras") else 0
        for j in getattr(extra, "active", range(first, len(b))):
            q = b.copy()
            q[j] += step
            more[:, j] = (extra(q[:n], q[n:].reshape(-1, 9)) - t) / step
        return np.r_[mat, more]

    r = least_squares(
        residual,
        start if seed is None else seed,
        jac=jac,
        x_scale=sig,
        loss=loss,
        f_scale=2.0,
        max_nfev=steps,
        ftol=1.0e-7,
    )
    r.cov = np.linalg.pinv(r.jac.T @ r.jac, rcond=1e-12)
    r.err = raw(r.x)
    r.pts = world(r.x)
    r.par = dict(zip(p, r.x[:n]))
    r.cameras = r.x[n:].reshape(-1, 9)
    r.data = {}
    if show:
        print(len(views), "frames", len(ids), "marks", "cost %.2f" % r.cost)
        if detail:
            print(
                *[
                    f"{k}={v:.2f}±{s:.2f}"
                    for (k, v), s in zip(r.par.items(), np.sqrt(np.diag(r.cov)))
                ]
            )
    for i, (tag, w, h, *_) in enumerate(views):
        j = n + 9 * i
        cam = r.cameras[i].copy()
        sd = np.sqrt(np.linalg.eigvalsh(r.cov[j : j + 2, j : j + 2])[-1])
        cam[6] = np.exp(cam[6]) / max(w, h)
        cam[7] /= w
        cam[8] /= h
        cam[3] %= 360
        e = r.err[ids == i]
        res = (np.mean((e / sdev[ids == i, None]) ** 2)) ** 0.5
        peak = np.linalg.norm(e, axis=1).argmax()
        names = np.array(labels)[ids == i]
        r.data[tag] = (cam, sd, res)
        if show:
            print(
                "%-11s %2d %6.1f %7.1f  az%5.1f  sd%4.1f  h%4.1f p%4.1f r%4.1f  f%.2f  c%.2f %.2f  e%.2f  %s%.1f"
                % (
                    tag,
                    len(e),
                    cam[0],
                    cam[1],
                    cam[3],
                    sd,
                    cam[2],
                    *cam[4:],
                    res,
                    names[peak],
                    np.linalg.norm(e[peak]),
                )
            )
        if show and (
            detail == 2 or isinstance(detail, (list, tuple, str)) and tag in detail
        ):
            print(" ".join(f"{k}{u:+.1f}/{v:+.1f}" for k, (u, v) in zip(names, e)))
    return r


def rays(c, us, vs):
    x, y, h, yaw, up, roll, log_f, ox, oy = c.T
    a, t, r = map(np.radians, (yaw, up, roll))
    ax = (us - ox) * np.cos(r) + (vs - oy) * np.sin(r)
    ay = (vs - oy) * np.cos(r) - (us - ox) * np.sin(r)
    f = np.exp(log_f)
    d = np.sin(t) * ay + np.cos(t) * f
    hh = np.sin(t) * f - np.cos(t) * ay
    zz = np.c_[np.cos(a) * ax + np.sin(a) * d, -np.sin(a) * ax + np.cos(a) * d, hh]
    return zz / np.maximum(np.linalg.norm(zz, axis=1)[:, None], 1.0)


def sensitivity(run, tests, only=(), base=None):
    """Print horizontal camera shifts in metres after each change in assumptions."""
    base = base or run(show=False)
    print(" " * 20, *[k.ljust(8) for k in base.data if not only or k in only])
    for desc, test in tests:
        r = run(show=False, **test)
        print(
            desc[:19].ljust(20),
            *[
                ("%4.1f" % np.linalg.norm(c[:2] - base.data[k][0][:2])).ljust(8)
                for k, (c, sd, err) in r.data.items()
                if not only or k in only
            ],
        )
