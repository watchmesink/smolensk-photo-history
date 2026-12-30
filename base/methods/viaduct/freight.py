"""Views east across the freight yard in 1941. Measurements on working crops.
All distances below refer to an approximate scene model, in metres relative
to 54.79 N 32.05 E. The present railway and roadway bound the old alignments approximately.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, sensitivity, local  # noqa: E402
import numpy as np  # noqa: E402

priors = dict(
    row=(818.0, 12.0),
    angle=(-1.5, 2.1),
    tx=(17.0, 7.0),
    gap=(7.1, 1.0),
    track=(5.0, 1.0),
    sx=(21.0, 9.0),
    swidth=(2.84, 0.33),
    distance=(56.0, 18.0),
    side=(14.0, 5.0),
    w=(8.0, 2.0),
    h=(5.4, 1.3),
    gable=(1.87, 0.64),
    fx=(215.0, 72.0),
    fy=(100.0, 37.0),
    fh=(14.0, 3.7),
    fw=(34.0, 10.0),
    chim=(6.0, 2.0),
    nx=(86.0, 32.0),
    ny=(57.0, 15.0),
    nz=(2.2, 0.6),
)


def model(
    row,
    angle,
    tx,
    gap,
    track,
    sx,
    swidth,
    distance,
    side,
    w,
    h,
    gable,
    fx,
    fy,
    fh,
    fw,
    chim,
    nx,
    ny,
    nz,
):
    rail = local(-390.0, row, angle)
    # T is the turret centre, L the centre of its track on the flatcar,
    # S the near end of the parallel burned wagon on the south side.
    d = dict(
        S=rail(sx, -track + swidth / 2, 3.8),
        S1=rail(sx, -track - swidth / 2, 3.8),
        S0=rail(sx, -track - swidth / 2, 1.0),
        Apex=rail(distance, -side, h + gable),
        C=rail(fx, fy, fh + chim),
        F=rail(fx, fy, fh),
        F0=rail(fx, fy, 1.0),
        N=rail(nx, ny, nz),
        N0=rail(nx, ny, 0.0),
    )
    for j in (0, 1, 2):
        d["T" + str(j)] = rail(tx + gap * j, 0, 3.43)
        d["L" + str(j)] = rail(tx + gap * j, -1.23, 1.29)
    for k, b in [("A", 1.0), ("B", -1.0)]:
        d[k] = rail(distance, -side + b * w * 0.5, h)
        d[k + "0"] = rail(distance, -side + b * w * 0.5, 0.0)
    # Factory frontage roughly perpendicular to the ray, width uncertain.
    d["FL"] = rail(fx - fw * 0.18, fy + fw * 0.27, fh)
    d["FR"] = rail(fx + fw * 0.42, fy - fw * 0.65, fh + 1.6)
    d["FR0"] = rail(fx + fw * 0.42, fy - fw * 0.65, 0.0)
    return d


views = [
    (
        "UR_smolensk_56",
        536,
        367,
        -390.0,
        811.0,
        89.0,
        "A:338,115 B:419,117 Apex:381,99 A0:338,160,1.5 B0:419,162 C:47,15 F:47,27 FR:106,35 FL:30,26,1.6 FR0:106,64 T0:274,274,1.9 T1:276,225,2 T2:276,203,2 N:89,94,1.6 S:331,196,2 S1:398,210,2",
        dict(r0=5.0, sy=14.0, f=0.93),
    ),
    (
        "UR_smolensk_57",
        536,
        358,
        -386.0,
        790.0,
        55.0,
        "T0:171,197 L0:172,240 T1:252,174,1.7 L1:258,203,1.6 S:287,177 S1:337,182 S0:331,244 C:376,31 F:376,44 FL:370,45 FR:433,42 FR0:433,76 N:343,92,1.6 A:516,94,1.5 A0:516,149,1.5",
        dict(sy=23.0, f=1.05),
    ),
    (
        "O858499040537",
        536,
        536,
        -386.0,
        780.0,
        67.0,
        "A:391,277 A0:391,362,1.35 Apex:463,246 C:303,164 F:303,191 FL:288,191 F0:303,235 FR:417,182,1.7 FR0:418,241,1.6 N:164,279,1.6 N0:164,307,1.7",
        dict(sy=24.0, f=1.54),
    ),
    (
        "O858499038745",
        536,
        536,
        -386.0,
        780.0,
        34.0,
        "T0:190,415,1.3 L0:190,472 T1:324,381,1.6 L1:332,436,1.5 S:387,378,1.6 S1:474,394,1.5 S0:465,491,1.8",
        dict(sy=24.0, f=1.54),
    ),
    (
        "P359645",
        536,
        357,
        -384.0,
        776.0,
        46.0,
        "A:452,89 B:518,90 Apex:485,74 A0:453,132,1.3 B0:517,130,1.4 S:78,162,2 S1:122,161,2",
        dict(sy=20.0, f=0.98),
    ),
]
# Segments along the rails or parallel fencing. A line ends at a vanishing
# point constrained by yaw, pitch, focal length and the assumed track angle.
lines = [
    [(0, 99, 88, 93), (0, 155, 172, 90), (0, 199, 138, 122)],
    [(0, 149, 344, 94), (0, 165, 351, 103), (0, 195, 309, 123)],
    [(0, 318, 164, 309), (0, 347, 337, 283), (0, 405, 238, 331), (0, 468, 257, 391)],
    [(0, 345, 536, 282), (0, 372, 536, 304), (0, 391, 503, 317), (0, 412, 536, 330)],
    [(0, 146, 295, 99), (0, 200, 273, 143)],
]


def run(v=views, axis=-390.0, line_error=9.0, tie=False, **kw):
    def extra(p, c):
        yaw, up, roll = np.radians(c[:, 3:6]).T
        a = np.pi * 0.5 - np.radians(p[1]) - yaw
        xx = np.sin(a)
        yy = np.cos(a) * np.sin(up)
        zz = np.cos(a) * np.cos(up)
        f = np.exp(c[:, 6])
        x = f * (xx * np.cos(roll) - yy * np.sin(roll)) + c[:, 7] * zz
        y = f * (xx * np.sin(roll) + yy * np.cos(roll)) + c[:, 8] * zz
        z = list((c[:, 0] - axis + 0.121 * (c[:, 1] - 815.0)) / 6.0)
        for i, k in enumerate(v):
            for x1, y1, x2, y2 in lines[views.index(k)]:
                du = x[i] - x1 * zz[i]
                dv = y[i] - y1 * zz[i]
                z.append(
                    ((x2 - x1) * dv - (y2 - y1) * du)
                    / max(1.0, np.hypot(du, dv))
                    / line_error
                )
        if tie:
            # Skeptical test: the two square crops could be adjacent, identically
            # scaled fragments of one wide photograph. Give them full freedom to
            # shift horizontally by widening the principal-point prior below.
            a, b = c[2:4]
            z.extend(
                (a[:7] - b[:7]) / np.array([0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.0001])
            )
            z.append((a[8] - b[8]) / 0.1)
        return np.array(z)

    if tie:
        inp = [
            (*x[:-1], dict(x[-1], dx=0.65, cx=(-30.0 if i == 2 else 566.0)))
            if i in (2, 3)
            else x
            for i, x in enumerate(v)
        ]
    else:
        inp = v
    return fit(
        priors,
        model,
        inp,
        loss="linear",
        h0=9.7,
        sh=2.3,
        roll=3.0,
        az=17.0,
        pitch=-9.0,
        sp=6.0,
        noise=0.013,
        dc=0.051,
        extra=extra,
        **kw
    )


if __name__ == "__main__":
    r = run()
    tests = [
        ("without fence", dict(omit=["N", "N0"])),
        ("no tank", dict(omit=["T0", "L0", "T1", "L1", "T2"])),
        ("no shed", dict(omit=["A", "A0", "B", "B0", "Apex"])),
        ("no stack", dict(omit=["FL", "FR", "FR0", "F", "F0", "C"])),
        ("no PastVu", dict(v=views[:-1])),
        ("no rail lines", dict(line_error=10000.0)),
        ("move track north", dict(changes=dict(row=(834.0, 3.0)))),
        ("east 14m", dict(axis=-376.0)),
    ]
    sensitivity(run, tests, only=[v[0] for v in views[2:4]], base=r)
    s = run(tie=True, show=False)
    if not (s.success and r.success):
        raise RuntimeError("The camera fit did not converge")
    print("Separate and common camera penalties", np.round([r.cost, s.cost], 1))
    print(
        "Approximate horizontal displacement for a shared exposure (px)",
        round(s.cameras[3, 7] - s.cameras[2, 7]),
    )
