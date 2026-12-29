"""Corner of the House of Specialists. Width on the south combines two
OpenStreetMap outlines, 98938949 and 98938961. The cornice steps are
approximate and parts of the north end are occluded."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, sensitivity, local  # noqa: E402

p = dict(
    x=(-216.77, 1.3),
    y=(-1917.86, 1.3),
    ang=(-4.3, 0.8),
    end=(67.2, 1.5),
    front=(120.0, 2.0),
    step=(23.0, 3.0),
    rise=(3.45, 0.84),
    h=(17.85, 1.25),
    par=(2.76, 0.54),
    first=(2.0, 0.41),
    vert=(3.45, 0.32),
    wing=(93.0, 9.0),
    slope=(-0.23, 1.03),
    chimney=(8.0, 1.6),
    behind=(8.8, 2.2),
    cross=(14.5, 2.8),
)


def model(
    x,
    y,
    ang,
    end,
    front,
    step,
    rise,
    h,
    par,
    first,
    vert,
    wing,
    slope,
    chimney,
    behind,
    cross,
):
    f = local(x, y, ang)
    q = {}
    for name, u, v in [
        ("A", 0.0, 0.0),
        ("B", -end, 0.0),
        ("C", 0.0, step),
        ("D", 0.0, front),
        ("E", 0.0, wing),
    ]:
        q[name] = f(u, v, h + slope * v / front)
        q[name + "e"] = f(u, v, h - par + slope * v / front)
        q[name + "0"] = f(u, v, slope * v / front)
        q[name + "u"] = f(u, v, h + rise + slope * v / front)
        q[name + "hi"] = f(u, v, h - par + rise + slope * v / front)
    q["T"] = f(-behind, cross, h + chimney)
    for i in range(17):
        for j in range(3):
            q["w%d%d" % (i, j)] = f(
                -end * (i + 0.58) / 17.0, 0.0, h - par - first - j * vert
            )
    return q


v = [
    (
        "P352455",
        735,
        490,
        -181,
        -1968,
        320,
        "A:355,80 Ae:355,137 B:29,217 Be:26,246 B0:26,368,2 C:514,161,1.6 Cu:515,120 Du:723,261,1.6 D0:719,353,1.75 w00:332,171 w10:299,182 w30:238,200 w90:121,234 w160:33,266,2 w02:329,288 w32:238,292",
        dict(f=1.09, xy=39, h0=2.3, sh=0.98, noise=0.010, pitch=4.5),
    ),
    (
        "P252413",
        735,
        490,
        -180,
        -1973,
        340,
        "A:242,6 Ae:241,53 Cu:346,25 C:344,63,1.4 Ce:344,103,1.75 Eu:509,153,1.7 E:510,191,1.7 w00:211,81 w10:170,81 w20:128,81 w30:89,81 w40:47,81 w02:208,179 w42:44,180",
        dict(f=1.44, xy=28, h0=1.62, sh=0.85, noise=0.009, pitch=-1.0),
    ),
    (
        "A0298",
        735,
        429,
        -172,
        -1984,
        318,
        "A:501,94 Ae:500,122 A0:492,230,1.7 B:177,126 Be:178,149 C:573,124,1.7 Cu:574,93 Ce:572,149,1.75 T:539,63,2 D:721,179,2 D0:714,257,2 w00:481,135 w10:458,136 w20:438,137 w30:414,138 w50:376,140 w110:269,148 w140:219,153 w160:186,157 w02:480,190 w32:414,190 w52:374,192 w112:267,192,1.5",
        dict(f=0.95, xy=42, h0=1.87, sh=1.12, noise=0.009, roll=5.0, pitch=0.6),
    ),
    (
        "A0299",
        735,
        425,
        -180,
        -1977,
        341,
        "A:311,50 Ae:310,79 Cu:369,51 C:369,83,1.35 Ce:369,103,1.55 T:329,20,1.8 Eu:470,121,1.6 E:472,141,1.8 w00:294,95 w10:269,96 w20:244,96 w30:218,97 w40:195,98 w60:157,101 w80:125,103 w100:84,105 w120:34,109 w02:293,153 w12:267,154",
        dict(f=1.08, xy=35, noise=0.0085, roll=4.0, h0=1.63, sh=0.75, pitch=-2.2),
    ),
]


def run(**kw):
    return fit(p, model, kw.pop("vs", v), **kw)


if __name__ == "__main__":
    run(detail=1)
    sensitivity(
        run,
        [
            ("no control", dict(vs=v[2:])),
            ("no step", dict(omit=["C", "Cu", "T", "Ce"])),
            ("no north", dict(omit=["Du", "D", "D0", "Eu", "E"])),
            ("no west", dict(omit=["B", "Be", "B0"])),
            ("higher", dict(changes=dict(h=(20.0, 0.41)))),
            ("long lens", dict(vs=[(*t[:-1], dict(t[-1], f=1.44)) for t in v])),
            ("size", dict(level=1.55)),
        ],
        only=["A0298", "A0299"],
    )
