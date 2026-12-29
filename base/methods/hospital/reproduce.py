"""Two sides of the prewar military hospital on Pokrovskaya Hill.
Approximate footprint from OSM way 78409455, metric coordinates in the city frame.
All observations are numeric, no images or network needed.
"""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit  # noqa: E402


def sensitivity(run, tests, only=(), base=None):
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


points = [
    (-452.3, 1644.4),
    (-449.7, 1635.4),
    (-455.1, 1633.9),
    (-448.0, 1608.9),
    (-442.3, 1610.6),
    (-438.4, 1596.6),
    (-443.7, 1595.1),
    (-437.4, 1572.8),
    (-432.6, 1574.1),
    (-429.7, 1563.8),
    (-473.7, 1551.4),
    (-478.3, 1567.6),
    (-449.7, 1575.7),
    (-455.5, 1595.9),
    (-461.9, 1594.1),
    (-465.0, 1604.9),
    (-458.1, 1606.9),
    (-464.9, 1631.0),
    (-475.2, 1628.1),
    (-477.8, 1637.2),
]
p = dict(
    H=(16.6, 1.3),
    F=(3.45, 0.49),
    T=(2.5, 0.9),
    W=(1.8, 0.85),
    E=(0.3, 1.0),
    L=(0.85, 1.3),
    Z=(0.88, 0.5),
)


def model(H, F, T, W, E, L, Z):
    v = {}
    for j, (x, y) in enumerate(points):
        k = str(j)
        if j in (4, 5):
            x += W
            y += W * 0.281
        if j in (14, 15):
            x -= L
            y -= L * 0.281
        if j in (0, 1, 8, 9):
            x += E
            y += E * 0.281
        for s, z in [
            ("", H),
            ("b", 0.0),
            ("a", H - F),
            ("d", H - F + 0.71),
            ("r", H + T),
            ("p", H + T + 1.24),
            ("z", H + Z),
        ]:
            v["P" + k + s] = (x, y, z)
    return v


east = (
    "R1199926",
    600,
    416,
    -402,
    1660,
    217,
    "P9:11,186 P9a:7,219 P9b:6,335 P8:47,175 P8a:45,212 P8b:43,335 P7:88,181 P7a:89,212 P7b:88,337 P5r:154,117 P5b:153,337 P4r:249,86 P4b:251,339 P3:307,125 P3a:306,168 P3b:306,341 P1z:481,53 P1a:474,137,1.6 P1b:479,348",
    dict(h0=2.15, sh=1.6, noise=0.0105, sx=18, sy=28, dc=0.11),
)
west = (
    "R1199626",
    600,
    413,
    -510,
    1660,
    140,
    "P19:109,73 P19a:107,152 P19b:109,407,1.7 P18:192,113 P18a:190,165 P18b:189,400,2 P15:269,177,1.8 P15a:268,225,2 P14:315,184,1.8 P14a:314,228,2 P11:583,231 P11a:582,260 P11b:580,366,3",
    dict(h0=4.8, sh=2.6, noise=0.015, sx=25.0, sy=23, dc=0.113, f=1.0, sf=0.33),
)
vf = [
    (
        "P1212209",
        246,
        164,
        -391,
        1639,
        236,
        "P8:24,45 P8a:24,59 P8b:24,106 P7:37,48 P7a:37,60 P7b:37,102 P5r:90,27 P5b:91,98 P4r:141,22 P4b:141,97 P3:149,32 P3a:149,50 P3b:150,96 P2:229,25 P1z:233,24 P1b:234,93",
        dict(h0=2.7, sh=2.0, noise=0.013, dc=0.133),
    ),
    (
        "P347585",
        246,
        164,
        -381,
        1552,
        303,
        "P9z:28,33 P9a:28,53 P9b:28,107,2 P8z:61,40 P8a:62,55 P8b:62,103,2 P5r:107,42 P5b:109,100 P4r:147,44 P4b:148,99 P1z:175,58,1.8 P0z:198,60 P0b:198,98",
        dict(h0=-1.05, sh=2, noise=0.014, dc=0.15),
    ),
]


def run(v=[east, west] + vf, **kw):
    return fit(p, model, v, **dict(dict(pitch=6.0, sf=0.57), **kw))


if __name__ == "__main__":
    r = run(detail=["R1199926", "R1199626"])

    tests = [
        ("no controls", dict(v=[east, west])),
        ("no portico", dict(omit=[k for k in r.pts if k[:2] in ("P4", "P5")])),
        ("no rear end", dict(omit=["P11", "P11a", "P11b"])),
        ("no attic", dict(omit=[k for k in r.pts if k.endswith("a")])),
        ("no base", dict(omit=[k for k in r.pts if k.endswith("b")])),
        ("wide", dict(f=0.83)),
        ("narrow", dict(f=1.91)),
        ("positive rise", dict(changes=dict(H=(18.0, 1.4)))),
        ("low", dict(changes=dict(H=(15.0, 1.4)))),
        ("relax", dict(level=1.7)),
    ]
    sensitivity(run, tests, only=["R1199926", "R1199626"], base=r)
