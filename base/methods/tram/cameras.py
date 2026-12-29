"""Re-estimate two cameras on the tram line on Pokrovskaya Hill."""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local, project, sensitivity  # noqa: E402

p = dict(
    x=(-326.2, 1.35),
    y=(1371.7, 2.0),
    a=(19.8, 1.45),
    w=(18.9, 0.9),
    l=(34.65, 1.1),
    h=(9.4, 0.95),
    cap=(2.2, 0.7),
    dip=(2.9, 0.95),
    win=(3.95, 0.36),
    step=(2.02, 0.16),
    ps=(6.0, 0.84),
    cr=(0.65, 0.18),
    cat=(45.0, 9.0),
    off=(2.2, 0.95),
    angle=(15.425, 0.67),
    slope=(0.049, 0.032),
)


def model(x, y, a, w, l, h, cap, dip, win, step, ps, cr, cat, off, angle, slope):
    t = local(x, y, a)
    out = {}

    def winm(k, u, v):
        for o, z in zip(
            ["", "H", "0", "z", "u", "v", "t"],
            [h, h + cap, 0, -dip, h - 2.46, h - 2.46 - win, h - 2.46 - 2 * win],
        ):
            out[k + o] = t(u, v, z)

    winm("N", 0, 0)
    winm("E", w, 0)
    winm("Z", 0, -l)
    winm("J", w, -l)
    winm("K", off, -l * 0.5)
    winm("G", w * 0.36, 0)
    winm("F", w * 0.32, 0)
    winm("B", off, -l + ps)
    for j in range(10):
        winm("D" + str(j), off, -l * 0.5 + (4.5 - j) * step)
    for j in range(9):
        winm("A" + str(j), w * 0.5 + (4.0 - j) * step, 0)
    for j, (u, v) in enumerate(
        [
            (off * 0.5, -l + ps),
            (0.0, -ps / 2),
            (0.0, -l + ps * cr),
            (0.0, -l + ps * (1 - cr)),
        ]
    ):
        winm("W" + str(j), u, v)
    out.update(
        T=(283.0, -132.0, cat),
        T0=(283.0, -132.0, cat - 54.0),
        L=(237.0, -144.0, cat - 21.0),
        T2=(283.0, -132.0, cat - 15.0),
        T3=(284.0, -111.0, cat - 18.0),
    )
    return out


road = local(-359.28, 1370, 15.425)


def rel(x, y):
    return local(0, 0, -15.425)(x + 359.28, y - 1370)[:2]


def extras(p, c, useway=True, usevp=True):
    res = []
    for v, t, st in zip(
        c,
        [0.0, 1.0, 0.0, -10.0, -3.6, -10.0, -43.0],
        [100.0, 6.0, 5.0, 2.7, 2.7, 3.2, 17.0],
    ):
        r, s = rel(*v[:2])
        if useway:
            res.append((r - t) / st)
    if usevp:
        a = np.radians(p[14])
        van = np.array([[np.sin(a), -np.cos(a), -p[15]]]) * 1e7
        u, v = project(c[4:5], van)[0]
        res.extend([(u - 855) / 48.0, (v - 571.0) / 31.0])
    return np.array(res)


views = [
    (
        "A0353",
        542,
        317,
        -441,
        1611,
        165,
        "E:109,111 N:153,106 E0:110,133 N0:154,126 GH:137,98,1.4 T:173,38 T0:174,62 L:193,51,2",
        dict(h0=19.0, sh=5.0, sx=8.0, sy=38.0, pitch=-10.0, noise=0.008),
    ),
    (
        "P2555279",
        246,
        164,
        -404,
        1551,
        164,
        "E:68,87 N:94,86 E0:68,96 N0:95,96 GH:80,83,2 T:97,70 T0:97,82,2",
        dict(h0=6.0, sh=3.0, sx=9.0, sy=10.0, pitch=-3.0, noise=0.0095),
    ),
    (
        "S682653",
        1181,
        780,
        -367,
        1463,
        156,
        "E:131,378 N:431,353 E0:132,484 N0:432,459 GH:323,329 A0u:160,412 A1u:200,410 A7u:386,402 T:632,308 T0:637,380 L:683,345,1.8",
        dict(h0=4.0, sh=2.0, sx=22.0, sy=48.0, pitch=-3.0, noise=0.012),
    ),
    (
        "A0354",
        493,
        338,
        -389,
        1430,
        152,
        "Z:123,116 Zz:123,161 B:105,112 KH:73,89 D0u:59,110 D9u:101,120 D0v:59,139 D9v:101,142 W0u:107,121 W0v:107,143 W0t:107,156 W2u:115,123 W3u:119,123 D8t:96,157 T:293,127 T0:295,146 L:315,139,1.8",
        dict(h0=3.0, sh=2.0, sx=23.0, sy=45.0, pitch=-2.0, noise=0.007),
    ),
    (
        "S819942",
        1020,
        1180,
        -374,
        1412,
        154,
        "Z:119,271 Zz:120,444 B:41,247 D8u:15,295 D9u:27,300 D8v:14,374 D9v:27,375 W0u:63,304 W0v:63,374 W0t:63,433 W2u:96,304 W3u:108,306 W2v:95,373 W3v:105,373 T:620,362 T0:618,421 L:664,388,2",
        dict(h0=1.1, sh=1.7, sx=20.0, sy=38.0, pitch=-6.0, noise=0.009),
    ),
]
p.update(
    bx=(-12.8, 6.6),
    by=(34.0, 24.0),
    azb=(15.0, 9.0),
    lev=(-1.7, 3.0),
    s=(2.65, 0.45),
    h1=(6.1, 1.0),
    q=(5.4, 0.84),
    bh=(4.0, 0.95),
    depth=(5.7, 1.3),
    wx=(21.0, 16.0),
    wy=(-112.0, 38.0),
    sp=(2.15, 0.37),
    pct=(9.0, 2.0),
    direction=(0.0, 12.0),
    sp2=(0.5, 0.17),
    sp3=(2.91, 0.54),
    sp4=(6.76, 0.7),
    sp5=(10.5, 0.73),
)


def buildings(
    bx,
    by,
    azb,
    lev,
    s,
    h1,
    q,
    bh,
    depth,
    wx,
    wy,
    sp,
    pct,
    direction,
    sp2,
    sp3,
    sp4,
    sp5,
    **kw,
):
    pts = model(**kw)
    r = local(*road(bx, by)[:2], azb)
    for k, x0, y0, z0 in [
        ("A", 0.0, 0.0, h1),
        ("B", -s * 1.95, 0.0, h1 + 0.48),
        ("C", -s * 3.1, 0.0, h1),
        ("G", -s * 3.1, -depth, h1),
        ("F", -s * 2.35, -1.0, h1 + bh),
        ("H", -s * 3.8, -1.0, h1 + bh),
        ("J", -s * 3.8, -depth, h1 + bh),
        ("T", -s * 1.04, -2.0, h1 + q),
        ("U", -s * 1.59, -2.0, h1 + q),
        ("X", -s * 0.92, -0.45, h1 + 0.63),
    ]:
        pts["S" + k] = r(x0, y0, z0 + lev)
        pts["S" + k + "0"] = r(x0, y0, lev)
        pts["S" + k + "y2"] = r(x0, y0, lev + h1)
        pts["S" + k + "y"] = r(x0, y0, lev + h1 * 0.52)
    for i in range(3):
        pts["s" + str(i)] = r(-(i + 0.5) * s, 0.0, lev + h1 * 0.757)
        pts["d" + str(i)] = r(-(i + 0.5) * s, 0.0, lev + h1 * 0.49)
    row = local(*road(wx, wy)[:2], kw["angle"] + direction)
    for j, dx in enumerate([0.0, sp2, sp3, sp4, sp5, 12.0]):
        pts["c" + str(j)] = row(-sp * dx, 0.0, pct - 5.0)
        pts["c" + str(j) + "0"] = row(-sp * dx, 0.0, -5.0)
    return pts


views[3] = (
    *views[3][:6],
    views[3][6]
    + " SA:388,140 SA0:388,237,2 SX:431,123 s0:419,166 ST:453,61 STy2:452,138,2 c0:266,154 c1:269,154 c2:285,154 c3:315,154 c4:342,154 c5:351,155",
    views[3][7],
)
views[4] = (
    *views[4][:6],
    views[4][6] + " c0:586,430 c1:597,430 c2:660,434 c3:757,438 c4:857,439 c5:894,440",
    views[4][7],
)
views.extend(
    [
        (
            "A0776",
            480,
            324,
            -388,
            1435,
            162,
            "T:180,134 T0:181,160 L:208,151,1.7 SA:310,130 SA0:310,231,2 SB:419,118 SX:367,118 s0:348,160 s1:390,163 s2:443,164 d0:348,183 d1:391,185 d2:442,190 ST:373,35 STy2:371,123 SU:400,38 SF:440,59,2 c0:147,167 c1:152,166 c2:173,166 c3:210,166 c4:245,167 c5:257,166",
            dict(h0=1.5, sh=2.0, pitch=-2.0, noise=0.0085),
        ),
        (
            "A0581",
            541,
            368,
            -429,
            1434,
            152,
            "T:313,141 T0:314,163 L:329,152,2 SA:22,168,2.5 ST:50,134 SU:58,134 SC:81,162,2 SF:84,124 SH:108,126 SJ:140,129 SJ0:140,252,2",
            dict(h0=2.0, sh=3.0, pitch=-2.0, noise=0.011),
        ),
    ]
)


def run(v=views, useway=True, usevp=True, **kw):
    return fit(p, buildings, v, extra=lambda pr, c: extras(pr, c, useway, usevp), **kw)


extra = [
    (
        "S819943",
        900,
        424,
        -366,
        1386,
        160,
        "c0:368,133 c1:379,137 c2:434,133 c3:522,128 c4:597,134,2 c5:636,131,2 T:411,85 T0:410,146 L:449,116",
        dict(h0=3.0, sh=3.0, noise=0.013, sx=18.0, sy=33.0, pitch=-4.0, f=1.8),
    ),
    (
        "A1027",
        612,
        387,
        -341,
        1341,
        159,
        "c0:96,81 c1:116,83 c2:155,75 c3:242,71 c4:302,71 c5:344,66 T:280,71 T0:282,107 L:305,90,2",
        dict(h0=0.0, sh=5.0, noise=0.017, sx=18.0, sy=33.0, pitch=-5.0, f=1.4),
    ),
]

new = [
    (
        "A0423",
        471,
        317,
        -345,
        1336,
        161,
        "c0:118,164 c1:129,165 c2:162,162 c3:222,162 c4:285,163 c5:310,161 T:191,171 T0:193,192 L:207,181",
        dict(noise=0.012, h0=4.0, sh=5.0, sx=17.0, sy=45.0, f=1.28, pitch=-4.0),
    ),
    (
        "A1404",
        456,
        309,
        -350,
        1350,
        154,
        "c0:229,175 c1:236,174 c2:267,174 c3:320,172 c4:376,172 c5:396,170 T:267,162 T0:268,190 L:288,176",
        dict(noise=0.011, h0=2.0, sh=4.0, sx=17.0, sy=45.0, f=1.58, pitch=-3.0),
    ),
    (
        "A1403",
        500,
        307,
        -333,
        1300,
        159,
        "c0:104,22 c1:130,41,1.5 c2:205,37 c3:320,6,2 T:230,158 T0:233,189 L:251,167",
        dict(noise=0.022, h0=-4.0, sh=6.0, sx=15.0, sy=33.0, f=1.81, pitch=-3.0),
    ),
]

j1 = (
    "JBG3670221",
    582,
    397,
    -357,
    1369,
    162,
    "c0:168,107 c1:175,108 c2:210,110 c3:267,112 c4:322,116 c5:345,116 T:175,66 T0:175,102 L:207,86",
    dict(h0=2.0, sh=3.0, noise=0.010, sx=18.0, sy=33.0, pitch=-4.0, f=1.55),
)
j2 = (
    "JBG3670194",
    708,
    466,
    -374,
    1412,
    160,
    "c0:290,281 c1:298,282 c2:336,285,1.9 c3:378,286 c4:408,286 c5:426,286 T:250,224 T0:251,267 L:285,248 SA:601,259 SA0:602,371,1.6 SX:669,250,2",
    dict(h0=1.0, sh=3.0, noise=0.011, sx=18.0, sy=33.0, pitch=-4.0, f=1.55),
)
keys = [j1[0], j2[0]]


def calc(**kw):
    return run(v=views + extra + new + [j1, j2], **kw)


if __name__ == "__main__":
    r = calc(detail=keys)
    for t in keys:
        v = r.data[t][0]
        print(
            t,
            rel(*v[:2]),
            "axis to center",
            v[3] + np.degrees(np.arctan2(0.5 - v[7], v[6])),
        )
    sensitivity(
        calc,
        [
            ("no L", dict(omit=["L"])),
            ("no edges", dict(omit=["c0", "c1", "c4", "c5"])),
            ("no height", dict(omit=["T0", "L"])),
            ("no road", dict(useway=False)),
            ("loose", dict(level=1.5)),
            ("no S", dict(omit=["SA", "SA0", "SX"])),
            ("linear", dict(loss="linear")),
        ],
        base=r,
        only=keys,
    )
