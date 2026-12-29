"""Photographs of the north side of Sennaya Square.
The prewar sewing factory has five windows in the western part of
the upper floor and seventeen to the east. Fourteen lower openings.
Compare the two small triangular pediments above the first five.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, sensitivity, local  # noqa: E402

p = dict(
    x=(-52.2, 3.8),
    y=(541.9, 3.2),
    ang=(2.2, 1.9),
    span=(56.7, 4.6),
    seg=(0.248, 0.021),
    top=(13.25, 1.20),
    inc=(0.44, 0.36),
    cap=(1.03, 0.22),
    pipe=(0.57, 0.14),
    high=(1.97, 0.45),
    up_h=(2.2, 0.36),
    mid=(5.57, 0.58),
    win_h=(2.60, 0.35),
    lo=(3.47, 0.50),
    belt=(4.72, 0.46),
    vert=(1.0, 0.026),
)


def factory(
    x, y, ang, span, seg, top, inc, cap, pipe, high, up_h, mid, win_h, lo, belt, vert
):
    f = local(x, y, ang)
    q = {}

    def point(k, t, z):
        q[k] = f(t * span, 0.0, z + inc * t)

    for name, t in [("W", 0.0), ("E", 1.0), ("J", seg)]:
        point(name, t, top)
        point(name + "b", t, belt)
        point(name + "z", t, 0.0)
        point(name + "c", t, top - cap)
    for i in range(22):
        t = (
            seg * (i + 0.54) / 5.08
            if i < 5
            else seg + (1 - seg) * (i - 5 + 0.63) / 17.26
        )
        for k, z in [
            ("U", top - high),
            ("L", top - high - up_h),
            ("M", top - mid),
            ("N", top - mid - win_h),
        ]:
            point(k + str(i), t, z if i < 5 else z * vert)
        if i in (1, 3):
            point("T" + str(i), t, top - 0.24)
    for i in range(14):
        t = (
            seg * (i + 0.54) / 5.08
            if i < 5
            else seg + (1 - seg) * (i - 5 + 0.48) / 9.06
        )
        point("D" + str(i), t, lo if i < 5 else lo * vert)
        point("B" + str(i), t, 0.17)
    for i, t in enumerate(
        (
            seg * 0.547,
            seg * 0.942,
            seg + (1 - seg) * 5 / 17.0,
            seg + (1 - seg) * 11 / 17.0,
        )
    ):
        point("R" + str(i), t, top - pipe * (i < 2))
        point("H" + str(i), t, top - mid - 0.53)
    return q


v = [
    (
        "P829408",
        669,
        446,
        -91.9,
        508.8,
        46.0,
        "W:237,55 Wb:242,248 Wz:240,339,2 J:400,119,1.6 Jb:402,266 E:596,191 Eb:597,280,1.6 Ez:595,314,1.8 T1:293,67 T3:360,95,2 M0:254,182 M2:330,197 M3:359,200 M4:387,208 M5:418,214 M7:452,219,1.6 M21:589,250,1.6 D0:255,267 D2:331,272 D4:389,276 D5:416,281 D6:449,285 D7:477,287 D8:501,289 D9:523,292 U0:252,89 U2:330,111 U4:386,135,2",
        dict(xy=20.0, pitch=5.0, noise=0.0088, f=0.97),
    ),
    (
        "M412a",
        910,
        601,
        17.0,
        498.0,
        325.0,
        "W:166,110 Wc:166,122 Wb:166,196 J:237,98 E:531,47 Eb:534,180 Wz:169,228,2 Ez:534,234,3 T1:187,109 T3:215,103 M0:175,160 M2:202,158 M4:233,156 M5:251,154 M9:300,150 M11:330,148 M15:393,142 M18:447,140 M21:509,132 D2:205,205 D4:235,203 D5:254,205 D6:278,205 D8:333,204 D9:364,203 D10:397,202 D11:431,200 D12:468,199 D13:510,197 U5:250,117 U9:303,108 U18:448,88 U21:509,79 N21:509,168 R2:308,89 R3:404,71",
        dict(xy=25.0, noise=0.006, pitch=-4.0, f=0.93, sh=1.5, dc=0.085),
    ),
    (
        "P759042",
        772,
        515,
        16.0,
        503.0,
        324.0,
        "W:95,8,2 Wc:97,26 Wb:99,160 Eb:768,137,1.5 Jb:211,157 D3:179,181 D4:203,179 D12:641,174 D13:735,169 B12:644,277,2 B13:736,279,2 M0:110,103 M2:154,98 M4:203,91 M5:233,86 M7:277,82 M10:348,72 M12:403,63 M15:493,49 M19:641,35 M21:734,24 N0:109,147 N5:233,138 N18:602,113 N21:736,103 U2:154,38 U4:203,21 U7:277,9 H2:336,95 H3:510,73",
        dict(xy=25.0, noise=0.0078, pitch=-4.0, f=1.13, dc=0.081),
    ),
]
extra_views = [
    (
        "A1284",
        450,
        621,
        1.0,
        511.0,
        313.0,
        "M1:157,37 M2:186,32 M3:214,27 M4:245,20 M5:284,17 M6:312,12 M7:340,9 M8:369,7 M9:401,3 N2:185,73 N3:214,71 N4:244,68 N6:313,63 N9:402,52 H0:196,41 H1:255,30 H2:418,16 D3:216,108 D4:245,107 D6:345,110,1.5 B3:217,165,1.75 B4:246,160,1.4",
        dict(
            xy=23.0,
            h0=1.53,
            sh=0.55,
            noise=0.0088,
            f=1.41,
            pitch=-7.0,
            dc=0.092,
            roll=5.0,
        ),
    ),
    (
        "A1294",
        450,
        629,
        0.0,
        510.0,
        331.0,
        "M7:7,135 M8:39,127 M9:75,122 M10:112,116 M11:152,107 M12:195,99 M13:242,90 M14:290,79 M15:345,69 M16:402,56 N8:39,192 N9:75,190 N15:345,150,1.5 N16:406,144 H2:92,128 H3:371,70 U8:38,47 U9:72,38 U10:109,26 U11:148,15 L8:40,95 L10:111,79 L16:399,14 D6:15,248,1.4 D7:84,243",
        dict(
            xy=24.0,
            h0=1.53,
            sh=0.64,
            noise=0.0093,
            f=1.54,
            pitch=-3.0,
            dc=0.094,
            roll=5.0,
        ),
    ),
    (
        "A1307",
        450,
        627,
        0.5,
        511.0,
        301.0,
        "T1:267,72 T3:326,52 U1:266,102 U2:299,89 U3:331,81 U4:362,74 U5:407,63 U6:442,52 L3:332,121 L4:364,115 L5:405,104 M3:334,156 M4:367,151 M5:410,143 M6:443,136 N4:369,201 N6:444,189 D4:372,248 D5:418,248 R0:299,69,1.45 R1:370,40,1.75 H1:377,157 Jb:384,224,1.65",
        dict(
            xy=23.0,
            h0=1.53,
            sh=0.55,
            noise=0.0093,
            f=1.49,
            pitch=-4.5,
            dc=0.08,
            roll=5.0,
        ),
    ),
]


def run(*, vs=v + extra_views, near=4.5, **kwargs):
    def ties(p, c):
        return ((c[4:, :2] - c[3, :2]) / near).ravel()

    return fit(p, factory, vs, extra=ties if len(vs) > 4 else None, **kwargs)


if __name__ == "__main__":
    r = run(detail=1)
    sensitivity(
        run,
        [
            ("no ties", dict(near=1000.0)),
            ("no ground", dict(omit=["B3", "B4", "B7", "Wz", "Ez", "B12", "B13"])),
            (
                "no pediments",
                dict(omit=["T1", "T3", "R0", "R1", "H0", "H1", "H2", "H3"]),
            ),
            ("no lower windows", dict(omit=["D" + str(i) for i in range(14)])),
            ("smaller building", dict(changes={"span": (50.0, 1.4)})),
            ("taller building", dict(changes={"top": (15.6, 0.47)})),
            ("relax priors", dict(level=1.8)),
        ],
        only=[v[0] for v in extra_views],
        base=r,
    )
