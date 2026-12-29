"""Sight lines from Pyatnitsky road viaduct toward the cathedral.
Metric coordinates relative to 54.79 N 32.05 E. Assumed heights and offsets are
tested below. No buildings in the middle distance have known surveyed coordinates.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, sensitivity  # noqa: E402

p0 = dict(
    levels=(26.0, 7.0),
    px=(-258.0, 48.0),
    py=(656.0, 42.0),
    pz=(24.0, 5.0),
    gx=(-287.0, 50.0),
    gy=(700.0, 46.0),
    gz=(9.5, 2.1),
    qx=(-254.0, 52.0),
    qy=(682.0, 50.0),
    qz=(10.0, 2.2),
    tx=(-250.0, 47.0),
    ty=(654.0, 45.0),
    tz=(15.0, 2.8),
    nx=(-319.0, 44.0),
    ny=(718.0, 33.0),
    nz=(8.1, 2.0),
)


def model(levels, px, py, pz, gx, gy, gz, qx, qy, qz, tx, ty, tz, nx, ny, nz):
    return dict(
        H=(287.0, -131.0, levels + 61.0),
        B=(237.6, -144.6, levels + 32.0),
        E=(287.0, -131.0, levels + 30.0),
        P=(px, py, pz),
        G=(gx, gy, gz),
        Q=(qx, qy, qz),
        G0=(gx, gy, 0.0),
        T=(tx, ty, tz),
        N=(nx, ny, nz),
        N0=(nx, ny, 0.0),
    )


# H, E and B indicate the top and eaves of the cathedral and the bell tower.
# P is a narrow stack. T is the tall gable with an arched attic opening.
# G and Q are the two gables in the foreground. N is the nearer ruined chimney.
views = [
    (
        "P643661",
        536,
        357,
        -395.0,
        860.0,
        142.0,
        "H:358,70 E:358,96 P:398,85 T:370,124 G:428,155 G0:428,217,1.6 Q:501,151",
        dict(sy=31.0),
    ),
    (
        "A1444",
        536,
        395,
        -402.0,
        829.0,
        139.0,
        "H:389,216 E:389,240 B:429,241 P:367,230,1.5",
        dict(sy=37.0, f=1.94),
    ),
    (
        "A1472",
        536,
        368,
        -394.0,
        818.0,
        151.0,
        "H:197,135 E:197,147 B:224,151 P:165,137 T:134,163,2.1 G:148,192,1.3 G0:148,249,1.6 Q:209,191",
        dict(sy=42.0),
    ),
    (
        "A1475",
        536,
        380,
        -387.0,
        790.0,
        137.0,
        "H:319,116 E:319,132 B:349,134 P:208,110 T:163,146 G:96,179,1.5 G0:96,255,1.6 Q:147,171 N:215,176 N0:219,329,1.7",
        dict(sy=49.0),
    ),
    (
        "A0156",
        536,
        347,
        -386.0,
        781.0,
        127.0,
        "H:486,96 E:486,114 P:349,95 T:301,140 G:226,182 G0:226,260,1.6 Q:280,170 N:363,169 N0:374,323,2.1",
        dict(sy=53.0),
    ),
]


def run(*, shift=0.0, axis=7.0, spread=1.0, **kw):
    v = [(*r[:-1], {**r[-1], "sy": r[-1]["sy"] * spread}) for r in views]

    def extra(p, c):
        return (c[:, 0] - (-391.0 - 0.121 * (c[:, 1] - 815.0) + shift)) / axis

    return fit(
        p0,
        model,
        v,
        extra=extra,
        h0=9.6,
        sh=1.85,
        f=1.55,
        noise=0.0065,
        sf=0.34,
        pitch=-1.0,
        roll=2.0,
        xy=35,
        dc=0.059,
        **kw
    )


if __name__ == "__main__":
    r = run(detail=1)
    sensitivity(
        run,
        [
            ("no stack", dict(omit=["P"])),
            ("no bell tower", dict(omit=["B"])),
            ("no gables", dict(omit=["G", "G0", "Q", "T"])),
            ("no near chimney", dict(omit=["N", "N0"])),
            ("axis east", dict(shift=14.0)),
            ("axis west", dict(shift=-14.0)),
            ("loosen along axis", dict(spread=2.0)),
            ("lower hill", dict(changes=dict(levels=(17.0, 2.0)))),
            ("higher hill", dict(changes=dict(levels=(36.0, 2.0)))),
            ("loosen priors", dict(level=1.55)),
        ],
        base=r,
    )
