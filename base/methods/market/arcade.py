"""Blind arches along the north of the Lower Market.
The number of arches has to allow for obstruction by two notice boards.
The rear block and the links to the photograph of a man with a can are provisional."""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local  # noqa: E402

p = dict(
    x=(16.0, 6.0),
    y=(543.0, 4.0),
    ang=(2.0, 2.0),
    step=(4.58, 0.65),
    ht=(8.0, 1.0),
    ledge=(4.6, 0.59),
    arc=(2.05, 0.34),
    width=(2.2, 0.33),
    rise=(0.86, 0.27),
    rx=(103.0, 30.0),
    ry=(590.0, 25.0),
    theta=(-52.0, 27.0),
    stride=(3.18, 0.39),
    rh=(12.7, 1.5),
    rz=(0.1, 1.2),
    ru=(2.7, 0.44),
    wing=(2.8, 0.46),
    cap=(0.28, 0.13),
    rw=(8.5, 2.1),
)


def model(
    x,
    y,
    ang,
    step,
    ht,
    ledge,
    arc,
    width,
    rise,
    rx,
    ry,
    theta,
    stride,
    rh,
    rz,
    ru,
    wing,
    cap,
    rw,
    n=6,
    s=0,
):
    f = local(x, y, ang)
    q = {}
    for i in range(n):
        u = (i + 0.78) * step
        for k, dx, z in [
            ("t", 0.0, ht),
            ("a", 0.0, ledge + arc),
            ("l", -0.5 * width, ledge + arc * 0.31),
            ("r", 0.5 * width, ledge + arc * 0.31),
            ("b", 0.0, ledge),
            ("d", 0.0, ledge - rise),
            ("g", 0.0, 0.26),
        ]:
            q[k + str(i)] = f(u + dx, 0.0, z)
    for k, u in [("W", 0.0), ("E", (n + 0.44) * step)]:
        q[k] = f(u, 0.0, ht)
        q[k + "b"] = f(u, 0.0, ledge)
        q[k + "z"] = f(u, 0.0, 0.0)
    for i in range(3):
        for k in ("t", "a", "l", "r", "b", "d"):
            q["s" + k + str(i)] = q[k + str(i + 1 + s)]
    for i in range(5):
        for k in ("t", "a", "l", "r", "b", "d", "g"):
            q["w" + k + str(i)] = q[k + str(n - 5 + i)]
    rear_frame = local(rx, ry, theta)
    for i in range(4):
        for k, dz in [
            ("u", 0.0),
            ("v", -0.93 * ru),
            ("z", -1.6 * ru),
            ("k", -2.85 * ru),
        ]:
            q[k + "r" + str(i)] = rear_frame(stride * (i - 1.5), 0, rh + rz + dz)
    q["RL"] = rear_frame(-2.39 * stride, 0.0, rh + rz)
    q["RR"] = rear_frame(2.35 * stride, 0.0, rh + rz)
    q["RO"] = rear_frame(2.35 * stride + wing, 0.0, rh + rz - ru)
    q["RB"] = rear_frame(2.35 * stride + wing, 0.0, rz)
    q["ROe"] = rear_frame(2.35 * stride + wing, rw, rh + rz - ru - cap)
    return q


a = (
    "M412b",
    656,
    470,
    23.0,
    504.0,
    28.0,
    "W:101,117 Wb:101,164 a0:143,132,2 a1:196,135 l1:188,147 r1:206,147 b1:196,156 t1:196,121 t4:335,128 a4:335,138 b4:335,160 l5:364,154 r5:380,154 a5:372,142 b5:372,162 E:394,131,3",
    dict(f=1.18, xy=24.0, az=28.0, pitch=-4.0, noise=0.008),
)
b = (
    "A1228",
    462,
    628,
    13.0,
    509.0,
    33.0,
    "wa0:5,39,2 wa1:69,45 wl1:57,67 wr1:83,67 wb1:69,79 wd1:71,102 wt1:69,22 wa2:129,53 wl2:116,73 wr2:143,74 wb2:130,86 wt2:131,32 wa3:184,60 wa4:231,63 wb3:184,90 wb4:231,91 wl4:222,81 wr4:241,81 E:268,59 Eb:268,94 RL:292,53 ur0:308,55 ur1:330,54 ur2:353,53 vr0:308,75 vr2:353,74 zr0:308,91 zr2:353,90,1.7",
    dict(
        f=1.29,
        h0=1.53,
        sh=0.55,
        xy=21.0,
        noise=0.008,
        roll=3.0,
        pitch=-12.0,
        dc=0.092,
        sp=11.0,
    ),
)
c = (
    "A1467",
    462,
    626,
    10.0,
    509.0,
    29.0,
    "wa0:71,20 wl0:53,44 wr0:88,43 wb0:72,56 wd0:70,86 wg0:70,161,1.6 wa1:141,30 wl1:127,52 wr1:155,53 wb1:142,64 wa2:204,35 wl2:192,59 wr2:217,58 wb2:204,68 wt2:205,16 wa3:257,44 wb3:258,74 wd3:255,93,1.9 wa4:302,49 wb4:303,76 wd4:303,98 E:337,45 Eb:337,79 RR:428,40 RO:442,59 ur0:341,44 ur1:363,43 ur2:386,42 ur3:409,41 vr0:340,64 vr3:409,63 zr1:362,79 zr3:408,77 kr2:388,96,2",
    dict(
        f=1.29,
        h0=1.53,
        sh=0.55,
        xy=21.0,
        noise=0.008,
        roll=3.0,
        pitch=-13.0,
        dc=0.092,
        sp=11.0,
    ),
)
d = (
    "A1288",
    580,
    426,
    45.0,
    508.0,
    -19.0,
    "st0:242,85,1.6 st1:325,79,1.6 st2:411,74,1.6 sa0:243,112 sl0:228,133,2 sr0:260,132 sb0:242,141 sd0:242,162 sa1:325,109 sl1:305,131 sr1:343,131 sb1:325,139 sd1:325,159 sa2:414,104 sl2:393,126 sr2:436,126 sb2:413,135 sd2:415,158",
    dict(f=1.24, xy=21.0, az=25.0, noise=0.007, roll=2.0, pitch=-1.0, h0=1.65, sh=0.56),
)
e = (
    "A1310",
    580,
    406,
    45.0,
    510.0,
    -9.0,
    "sa1:83,11 sl1:59,38,1.6 sr1:106,37 sb1:83,45 sd1:85,76 sa2:194,9 sl2:168,35 sr2:219,34 sb2:194,44 sd2:195,74",
    dict(f=1.51, xy=21.0, az=25.0, noise=0.007, roll=2.0, pitch=-5.0, h0=1.61, sh=0.54),
)
f = (
    "A1118",
    423,
    595,
    31.0,
    520.0,
    58.0,
    "ur2:5,21 ur3:27,20 vr2:5,42 vr3:27,41 zr3:27,58 RR:46,19 RO:68,39 RB:68,126,2 ROe:83,42,1.6",
    dict(
        f=1.22,
        xy=38.0,
        az=39.0,
        noise=0.0081,
        roll=3.0,
        pitch=-12.0,
        h0=1.55,
        sh=0.75,
        dc=0.106,
    ),
)


def run(*, vs=[a, b, c, d, e], n=6, s=0, near=5.0, **o):
    def ties(p, c):
        return np.r_[(c[2, :2] - c[1, :2]) / near, (c[4, :2] - c[3, :2]) / near]

    ties.last_cameras = len(vs)
    return fit(p, lambda **kw: model(n=n, s=s, **kw), vs, extra=ties, **o)


rear = [
    k
    for k in model(**{k: t[0] for k, t in p.items()})
    if k.startswith(("R", "ur", "vr", "zr", "kr"))
]
# Subset for estimating the arcades independently of the block behind them.
if __name__ == "__main__":
    rr = run(omit=rear, detail=1)
    for t, dic in [
        ("no ties", dict(near=150.0)),
        ("longer row", dict(n=7)),
        ("kiosk east", dict(s=2)),
        ("kiosk west", dict(s=-1)),
        ("lower", dict(changes={"ht": (6.7, 0.32)})),
        ("step", dict(changes={"step": (4.05, 0.19)})),
        ("loose", dict(level=1.65)),
        ("rear", {}),
        ("south-facing", dict(changes={"theta": (2.0, 2.8)})),
        ("west-facing", dict(changes={"theta": (-88.0, 3.2)})),
        ("man with can", dict(vs=[a, b, c, d, e, f])),
    ]:
        if t in [
            "no ties",
            "longer row",
            "kiosk east",
            "kiosk west",
            "lower",
            "step",
            "loose",
        ]:
            dic["omit"] = rear
        if t != "man with can":
            dic["seed"] = rr.x
        z = run(**dic, show=False)
        print(
            t,
            round(z.cost, 1),
            [tuple([round(x[0]), round(x[1]), round(x[3]) % 360]) for x in z.cameras],
        )
