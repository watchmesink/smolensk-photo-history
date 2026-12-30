"""Street south of the temporary platform. Local metres east and north from 54.79 N, 32.05 E.
Inputs are points measured on small copies of four photographs. See README.md for assumptions.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local, sensitivity

p = dict(
    x=(61.95, 1.0),
    y=(765.2, 1.2),
    ang=(3.4, 0.62),
    l=(28.7, 0.85),
    z=(9.32, 0.72),
    hg=(1.34, 0.34),
    z1=(7.23, 1.44),
    ln=(19.0, 5.0),
    dj=(1.1, 1.55),
    z2=(4.95, 0.58),
    zx=(7.0, 0.85),
    x2=(80.5, 1.81),
    y2=(780.0, 6.5),
    e=(7.85, 2.85),
    b=(4.55, 0.65),
    pole=(7.0, 1.4),
    px=(77.8, 1.8),
    py=(774.0, 11.0),
    arc=(6.0, 1.0),
    ay=(695.0, 21.0),
    ax=(73.0, 2.4),
    cat=(85.0, 7.0),
    gap=(22.0, 4.0),
    tilt=(0.0, 0.013),
)


def model(
    x,
    y,
    ang,
    l,
    z,
    hg,
    z1,
    ln,
    dj,
    z2,
    zx,
    x2,
    y2,
    e,
    b,
    pole,
    px,
    py,
    arc,
    ay,
    ax,
    cat,
    gap,
    tilt,
):
    g = local(x, y, ang)
    pts = {}
    for k, u, v, h in [
        ("L", 0, 0, z),
        ("M", 0, -l, z),
        ("N", dj, ln, z1),
        ("O", dj, 0, z1),
    ]:
        for t, w in [("", h), ("0", 0), ("g", h + hg), ("f", h / 2)]:
            pts[k + t] = g(u, v, w + v * tilt)
    r = local(x2, y2, ang)
    for k, v in [("J", 0), ("Jn", 0.5 * b), ("Js", -0.5 * b), ("S", -e), ("I", e)]:
        for t, w in [("", z2), ("0", 0), ("g", zx), ("f", z2 - 1.42)]:
            pts[k + t] = r(0, v, w + (y2 - y + v) * tilt)
    pts.update(
        C=(283.0, -134.0, cat),
        B=(237.6, -144.6, cat - gap),
        C0=(283.0, -134.0, cat - 45.5),
        P=(px, py, pole + (py - y) * tilt),
        P0=(px, py, (py - y) * tilt),
        A=(ax, ay, arc + (ay - y) * tilt),
        A0=(ax, ay, (ay - y) * tilt),
    )
    return pts


views = [
    (
        "P374954",
        246,
        164,
        68,
        830,
        166,
        "C:96,43 B:117,54,1.5 C0:95,65,1.4 M:188,51 M0:190,101,2 L:204,34 L0:204,108,1.5 N:227,41,2 N0:230,118,2 S:80,72 S0:82,114,1.8 Jg:69,57 J0:70,118,2 ",
    ),
    (
        "P653802",
        246,
        164,
        71,
        810,
        164,
        "C:95,59 B:117,72 C0:96,85,1.3 M:220,59 M0:223,126,1.5 S:54,74 S0:55,131,1.4 Jg:36,45 J0:36,132,1.6 ",
    ),
    (
        "R1084074",
        472,
        336,
        68,
        802,
        168,
        "C:257,140,1.55 L:449,32,1.6 L0:446,243,2 Jg:93,88,1.6 Jn:59,113,1.7 Js:129,130,1.5 S:148,135,2 P:140,94 A:320,151 A0:318,215,2",
    ),
    (
        "R1084070",
        472,
        316,
        68,
        802,
        174,
        "C:205,153,1.7 L:383,62 L0:385,244,2 Jg:52,112,1.6 Jn:15,136,2 Js:83,149 S:104,152,1.8 P:94,118 A:270,162 A0:271,216,2",
    ),
]


def run(**kwargs):
    return fit(p, model, views, noise=0.010, pitch=5.0, **kwargs)


if __name__ == "__main__":
    r = run(detail=2)
    sensitivity(
        run,
        [
            ("no L", dict(omit=["L", "L0"])),
            ("no 19", dict(omit=["L", "L0", "M", "M0", "N", "N0"])),
            (
                "no left",
                dict(omit=["Jg", "Jn", "Js", "J0", "I", "S", "S0", "P", "A", "A0"]),
            ),
            ("no N", dict(omit=["N", "N0", "I"])),
            ("no J", dict(omit=["Jg", "Jn", "Js", "J0"])),
            ("no poles", dict(omit=["P", "A", "A0"])),
            ("no S", dict(omit=["S", "S0"])),
            ("no C", dict(omit=["C", "C0", "B"])),
            ("long", dict(f=1.8)),
            ("wide", dict(f=0.9)),
            ("loose", dict(level=1.6)),
        ],
        base=r,
    )
