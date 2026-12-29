"""Joint estimates for four high oblique views of Smolensk's eastern wall.
No downloads. The inputs describe specific working crops, as explained in README.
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


# Coordinates in local city grid and elevations wrt Cathedral Hill. Approximate
# heights for ruined buildings. Ground and battlement levels vary separately.
pri = dict(
    za=(0.0, 4.0),
    av=(0.0, 4.0),
    orh=(0.0, 4.0),
    pod=(-9.0, 5.0),
    ves=(-4.0, 6.0),
    hh=(60.0, 2.0),
    height=(18.0, 2.0),
    oh=(21.0, 2.0),
    ph=(17.0, 2.0),
    vh=(17.0, 2.0),
    ur=(14.0, 4.0),
    br=(22.0, 4.0),
    xs=(15.0, 6.0),
)


def model(za, av, orh, pod, ves, hh, height, oh, ph, vh, ur, br, xs):
    q = dict(
        U=(882, -636, ur),
        B=(861, -632, br),
        R=(902, -334, orh + 10),
        H=(287.6, -131.1, hh),
        H0=(287.6, -131.1, 0.0),
        G=(237, -145, 30.0),
        BL=(4, 135, -36),
        BN=(-8, 209, -36),
        X=(696.5, -592.9, xs),
    )
    for k, x, y, z, h in [
        ("Z", 987.8, -726.1, za, height),
        ("A", 973.8, -556.2, av, height),
        ("O", 987.8, -394.2, orh, oh),
        ("P", 916, -211, pod, ph),
        ("V", 970, -16.5, ves, vh),
        ("D", 834, -815, za, height),
    ]:
        q[k] = (x, y, z + h)
        q[k + "0"] = (x, y, z)
        q[k + "l"] = (x - 9, y, z + h)
        q[k + "r"] = (x + 9, y, z + h)
    return q


v = [
    (
        "A0197",
        625,
        439,
        1410,
        -569,
        264,
        "Z:128,311 Z0:128,365 A:506,338 A0:506,393 U:390,284 B:404,261 D:171,251,1.8 X:521,262,2.5",
        dict(
            xy=154.0,
            h0=93.0,
            sh=43.0,
            pitch=-10.0,
            sp=12.0,
            f=1.36,
            dc=0.065,
            noise=0.012,
        ),
    ),
    (
        "A0542",
        625,
        419,
        1320,
        -125,
        232,
        "Z:45,82 Z0:45,110 A:160,133 A0:160,165 O:281,224 O0:281,263 P:617,361 P0:614,408 R:476,273 U:216,97 B:238,74",
        dict(
            xy=255.0,
            h0=209.0,
            sh=96.0,
            pitch=-22.0,
            sp=13.0,
            f=1.35,
            dc=0.065,
            noise=0.012,
        ),
    ),
    (
        "A1007",
        625,
        403,
        972,
        -514,
        355,
        "O:484,209 O0:484,355 Ol:423,210 Or:548,216 P:271,157 P0:271,212 V:443,119 V0:443,155 R:98,228",
        dict(
            xy=77.0,
            h0=43.0,
            sh=25.0,
            pitch=-9.0,
            sp=13.0,
            f=1.42,
            dc=0.065,
            noise=0.011,
        ),
    ),
    (
        "A0541",
        625,
        394,
        1460,
        -126,
        266,
        "P:110,309 P0:110,341 V:430,347 V0:430,384 H:321,107 H0:321,159 G:316,132,2 BL:489,155,2 BN:538,151,2",
        dict(
            xy=220.0,
            h0=196.0,
            sh=96.0,
            pitch=-12.0,
            sp=12.0,
            f=1.4,
            dc=0.065,
            noise=0.012,
        ),
    ),
]


def run(**kw):
    return fit(pri, model, v, **kw)


if __name__ == "__main__":
    r = run(detail=2)
    sensitivity(
        run,
        [
            ("omit gate", dict(omit=["A", "A0"])),
            ("loose", dict(level=1.6)),
            ("omit Pozdnyakova", dict(omit=["P", "P0"])),
            ("omit sem. + bridge", dict(omit=["X", "BL", "BN"])),
        ],
        base=r,
    )
