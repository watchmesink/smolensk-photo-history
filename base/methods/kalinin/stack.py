"""Estimate the stack position from two trackside photographs.
Axes in local metres east and north of 54.79 N, 32.05 E. See workshop.md.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local, project
from west import solve
from orient import run as fit_panorama

p = dict(
    zc=(13.0, 5.9),
    c1=(8.28, 0.81),
    cz=(15.68, 1.67),
    ca=(4.5, 1.14),
    fx=(-1743.0, 4.7),
    fy=(916.0, 2.8),
    fa=(0.0, 2.3),
    fdepth=(14.0, 5.0),
    wz=(2.0, 1.64),
    fw=(5.28, 0.85),
    bx=(-1721.0, 16.0),
    by=(891.0, 4.0),
    ba=(2.0, 5.0),
    bw=(1.34, 0.22),
    bz=(0.25, 0.84),
    bh=(2.51, 0.26),
    bd=(0.98, 0.25),
    blk=(0.52, 0.11),
    gx=(-1766.0, 9.2),
    gy=(969.0, 11.4),
    ga=(11.0, 5.2),
    gw=(4.6, 0.87),
    gh=(9.0, 1.7),
    gb=(3.0, 1.95),
    gd=(2.04, 0.45),
    tx=(-1825.0, 25.0),
    ty=(1012.0, 23.0),
    tz=(32.4, 6.7),
    tw=(1.43, 0.31),
    mx=(-1741.0, 7.0),
    my=(1017.0, 13.0),
    mz=(6.1, 5.2),
    r4=(875.4, 5.6),
    dr=(5.6, 0.75),
    dr2=(5.1, 0.69),
    dr3=(5.4, 0.74),
    rr=(2.6, 2.0),
    rr1=(0.0, 1.2),
    rr2=(0.0, 1.6),
    rr3=(0.0, 1.7),
    r0=(0.05, 0.08),
)


def model(
    zc,
    c1,
    cz,
    ca,
    fx,
    fy,
    fa,
    fdepth,
    wz,
    fw,
    bx,
    by,
    ba,
    bw,
    bz,
    bh,
    bd,
    blk,
    gx,
    gy,
    ga,
    gw,
    gh,
    gb,
    gd,
    tx,
    ty,
    tz,
    tw,
    mx,
    my,
    mz,
    r4,
    dr,
    dr2,
    dr3,
    rr,
    rr1,
    rr2,
    rr3,
    r0,
):
    q = {}
    c = local(-1822.55, 1149.6, -10.4)
    for n, x, y in [
        ("A", -17.0, 0.0),
        ("B", 17.0, 0.0),
        ("D", 16.0, 48.0),
        ("F", 17.0, 21.0),
        ("M", 0.0, 0.0),
        ("K", -c1, 0.0),
        ("T", c1, 0.0),
    ]:
        for s, h in [("t", cz), ("b", ca), ("m", ca + 1.0)]:
            q[n + s] = c(x, y, zc + h)
    for i in range(7):
        q["v" + str(i)] = c(c1 * (i - 3.0) / 3.0, -0.6, zc + cz - 2.8)
    f = local(fx, fy, fa)
    for k, x, y in [("L", -21.0, 0.0), ("E", 0.0, 0.0), ("N", 0.0, fdepth)]:
        for a, h in [("t", fw), ("0", 0.0), ("u", fw - 0.78)]:
            q[k + a] = f(x, y, wz + h)
    g = local(gx, gy, ga)
    for k, x in [("q", -gw), ("p", gw), ("g", 0.0)]:
        for a, h in [("t", gh), ("0", 0.85), ("h", gh + gd)]:
            q[k + a] = g(x, 0.0, gb + h)
    b = local(bx, by, ba)
    for k, x in [("h", 0.0), ("l", -bw), ("r", bw), ("s", -blk), ("u", blk)]:
        for a, h in [("t", bh), ("0", 0.0), ("h", bh + bd), ("d", 2.03)]:
            q[k + a] = b(x, 0.0, bz + h)
    for k, x in [("S", 0.0), ("Sa", -tw), ("Sb", tw)]:
        q[k] = (tx + x, ty, tz)
    q["Pt"] = (mx, my, mz + 8.0)
    q["Pb"] = (mx, my, mz)
    return q


v = [
    (
        "o188/48",
        229,
        229,
        -1707,
        846,
        343,
        "At:72,58 Bt:105,58,1.5 Dt:127,63 Mb:88,72,1.5 v0:80,62 v3:87,62 v6:96,62 Et:23,74,1.4 E0:24,98,1.9 Nt:48,80,1.45 N0:47,98,2. gh:63,61 qt:51,68 pt:76,68 p0:76,96,2. q0:51,97,2. hh:127,89 lt:115,101,1.5 rt:140,102,1.5 l0:116,126 r0:139,126 sd:121,104 ud:132,104 s0:121,126 u0:132,126 S:34,41 Sa:33,41 Sb:36,41 Pt:141,60,1.9",
        dict(f=1.69, xy=38.0, sh=1.11, h0=3.0, pitch=-1.0, dc=0.119, noise=0.0075),
    ),
    (
        "P644510",
        246,
        164,
        -1859,
        829,
        5,
        "At:115,49 Bt:154,49 v0:124,52 v3:134,52 v6:144,52 Mb:134,61 Ab:115,62,1.38 Bb:156,62,1.55 S:184,32 Sa:183,32 Sb:186,32",
        dict(f=1.59, xy=38.0, sh=1.14, h0=3.0, pitch=-1.0, dc=0.104, noise=0.0075),
    ),
]
tracks = [
    [(15.0, 188.8), (207.0, 200.8), (19.0, 203.0), (202.0, 215.7)],
    [(10.0, 162.5), (207.0, 170.8), (12.0, 169.0), (211.0, 178.0)],
    [(20.0, 148.0), (209.0, 152.0), (14.0, 152.0), (212.0, 159.0)],
    [(49.0, 137.0), (209.0, 140.0), (51.0, 140.0), (205.0, 143.0)],
]


def rail(b, cams, gauge=1.52, skip=()):
    d = dict(zip(p, b))
    cam = cams[0]
    r = []
    for j, ms in enumerate(tracks):
        if j in skip:
            continue
        t = local(
            -1700.0,
            d["r4"] - sum([d["dr3"], d["dr2"], d["dr"]][: 3 - j]),
            d["rr"] + d.get("rr" + str(j), 0.0),
        )
        for i, (u, v) in enumerate(ms):
            y = (1 if i < 2 else -1) * gauge * 0.5
            c1, c2 = project(
                np.array([cam, cam]),
                np.array([t(x, y, j * d["r0"]) for x in [-35.0, 17.0]]),
            )
            dv = v - c1[1] - (u - c1[0]) * (c2[1] - c1[1]) / (c2[0] - c1[0])
            r.append(dv / (1.37 if j > 1 else 1.21))
    return np.array(r)


def run(v=v, gauge=1.52, skip=(), **kw):
    return fit(
        p, model, v, **dict(dict(extra=lambda b, c: rail(b, c, gauge, skip)), **kw)
    )


def heldout(trial, camera):
    xyz = np.array([[trial.par[k] for k in ("tx", "ty", "tz")]])
    (tip,) = project(camera[None, :], xyz)
    return tip, np.linalg.norm(tip - [273.0, 94.0])


def main():
    camera = solve(show=False).cameras[0]
    print(
        "Scenario        Stack east, north, top   Projected tip, miss  October camera E, N and bearing"
    )
    for name, args in [
        ("Base", {}),
        ("Standard gauge", dict(gauge=1.435)),
        ("Omit rails", dict(extra=None)),
        ("Omit gate", dict(omit="gh qt pt p0 q0".split())),
        ("Omit stack", dict(omit="S Sa Sb".split())),
        ("Loose priors", dict(level=2.0)),
        ("East only", dict(v=v[:1])),
        ("West only", dict(v=v[1:], extra=None)),
    ]:
        r = run(show=False, **args)
        tip, miss = heldout(r, camera)
        # Pass only horizontal information. Ground elevation depends on the reference.
        changes = {
            k: (r.par[k], max(0.5, np.sqrt(r.cov[list(p).index(k), list(p).index(k)])))
            for k in ("tx", "ty")
        }
        o = fit_panorama(show=False, changes=changes)
        print(
            f"{name:15}",
            " ".join(
                f"{z:7.1f}"
                for z in [
                    r.par["tx"],
                    r.par["ty"],
                    r.par["tz"],
                    *tip,
                    miss,
                    *o.cameras[0, :2],
                    o.cameras[0, 3],
                ]
            ),
        )


if __name__ == "__main__":
    main()
