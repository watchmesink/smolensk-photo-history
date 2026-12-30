"""Directional test for the winter postal sidings. All units in m and px.
The origin for x and y is as in README.md, heights are approximate above
the churchyard. The scene and relative positions are uncertain.
"""
from geometry import fit, local
import numpy as np

P = dict(
    h=(39.0, 2.3),
    bf=(11.4, 1.3),
    vh=(39.0, 2.5),
    vx=(-812.4, 1.0),
    axis=(4.1, 0.95),
    x2=(-468.0, 14.0),
    y2=(647.0, 14.0),
    spacing=(15.0, 2.8),
    top=(45.0, 4.7),
    drop=(10.0, 3.0),
    # The white building is free to move. No present footprint is prescribed.
    wx=(-1010.0, 65.0),
    wy=(665.0, 30.0),
    ang=(0.0, 34.0),
    span=(38.0, 12.0),
    level=(10.0, 2.0),
    stove=(3.0, 1.4),
)


def model(
    h, bf, vh, vx, axis, x2, y2, spacing, top, drop, wx, wy, ang, span, level, stove
):
    g = local(-831.1, 712.2, axis)
    stacks = local(x2, y2, -48.0)
    u = local(wx, wy, ang)
    m = dict(
        B=g(0, 0, h),
        Bm=g(0, 0, h - bf),
        B0=g(0, 0, 0.4),
        V=g((vx + 831.1), 0, vh),
        W=u(0, 0, level),
        W0=u(0, 0, 1.3),
    )
    for j in range(5):
        m["F" + str(j)] = stacks((j - 1) * spacing, 0.0, top - (drop if j >= 2 else 0))
    for j, d in enumerate((0.1, 0.17, 0.34, 0.415, 0.68, 0.82, 0.925, 1.0)):
        m["C" + str(j)] = u(-d * span, 0, level + stove)
    return m


v = [
    (
        "HV6_4",
        754,
        508,
        -1260.0,
        735.0,
        100.0,
        "B:282,101 Bm:282,120 V:276,103 B0:282,178,2.4 F0:313,126 F1:324,126 F2:334,136 F3:343,137 F4:352,137 "
        "W:369,138 W0:369,168,2 C0:389,135 C1:400,129 C2:428,132 C3:440,128 C4:484,126 C5:509,122 C6:534,123 ",
        dict(sx=170.0, sy=80.0, h0=4.4, sh=2.0, f=1.28),
    ),
    (
        "P1242385",
        848,
        569,
        -1268.0,
        743.0,
        91.0,
        "B:449,129 Bm:449,148 B0:449,193,2.6 V:440,133,2 W:489,157 W0:489,192,2 "
        "C0:511,152 C1:523,148 C2:555,153 C3:565,148 C4:612,148 C5:640,146 C6:663,144",
        dict(sx=63.0, sy=43.0, h0=3.1, sh=1.6, f=1.01),
    ),
]


def run(changes=None, prior=None, omit=(), obs=None, **kwargs):
    views = v if obs is None else obs
    if prior:
        a, b, da, db = prior
        views = [
            (*views[0][:3], a, b, *views[0][5:-1], dict(views[0][-1], sx=da, sy=db)),
            *views[1:],
        ]
    return fit(
        P,
        model,
        views,
        noise=0.004,
        dc=0.046,
        roll=1.8,
        sp=7.0,
        pitch=-4.0,
        sf=0.33,
        changes=changes or {},
        omit=omit,
        **kwargs
    )


def related(std, base=None, free=False):
    # The series does not prove a fixed tripod. Allow the photographer to
    # walk along the platform and to shoot from different heights.
    base = base if base is not None else run(show=False)
    opts = dict(h0=4.0, sh=2.0, xy=std, f=1.13, sf=0.23)
    other = [
        (
            "HV5_4",
            416,
            268,
            -1300,
            748,
            125,
            "W:23,93 W0:23,115,2 C0:30,89 C1:34,87 C2:48,89 C3:54,87 C4:73,86 C5:82,86 C6:93,86",
            opts,
        ),
        (
            "HV5_5",
            416,
            262,
            -1300,
            748,
            117,
            "W:77,92 W0:77,112,2 C0:84,88 C1:90,85 C2:103,87 C3:109,86 C4:129,86 C5:138,85 C6:149,85",
            opts,
        ),
        (
            "HV6_3",
            416,
            279,
            -1300,
            748,
            77,
            "B:334,87 Bm:334,98,1.3 B0:334,125,2.4",
            opts,
        ),
    ]
    if free:
        opts = dict(opts, sf=0.4)
    for vv in other:
        w = (*vv[:3], *base.cameras[0, :2], *vv[5:7], opts)
        r = fit(
            {},
            lambda: base.pts,
            [w],
            noise=0.004,
            dc=0.052,
            roll=1.8,
            sp=8.0,
            pitch=-4.0,
            az=26.0,
            show=False,
        )
        print(vv[0], np.round(r.cameras[0, [0, 1, 3]], 1), round(r.data[vv[0]][1], 1))


if __name__ == "__main__":
    b = run(detail=2)
    for name, args in [
        (
            "spire and stacks alone",
            dict(omit=["C" + str(i) for i in range(8)] + ["W", "W0"]),
        ),
        ("no base", dict(omit=["B0"])),
        ("no power station", dict(omit=["F" + str(i) for i in range(5)])),
        ("shorter chimneys", dict(changes=dict(top=(38.0, 0.6)))),
        ("taller chimneys", dict(changes=dict(top=(53.0, 0.6)))),
        ("stacks further south", dict(changes=dict(y2=(630.0, 3.0)))),
        ("stacks further north", dict(changes=dict(y2=(665.0, 3.0)))),
        ("station west", dict(prior=(-1250.0, 850.0, 40.0, 9.0))),
        ("southern freight area", dict(prior=(-1268.0, 740.0, 40.0, 15.0))),
    ]:
        r = run(show=False, **args)
        print(name, np.round(r.cameras[0, [0, 1, 3]], 1), round(r.cost, 1))

    # A comparison using only the two independent landmarks.
    # Do not let a hypothetical position of the nearer house drive the result.
    omit = ["C" + str(i) for i in range(8)] + ["W", "W0"]
    for name, east, north in [
        ("passenger", -985, 852),
        ("northern tracks", -1300, 859),
        ("western sidings", -1300, 750),
        ("south edge", -1250, 680),
    ]:

        def variant(az, f):
            cam = (*v[0][:5], az, v[0][6], dict(v[0][-1], f=f))
            return run(
                show=False,
                obs=[cam],
                prior=(east, north, 0.15, 0.15),
                omit=omit,
                loss="linear",
            )

        r = min(
            [variant(100.0, 1.24), variant(125.0, 1.05), variant(113.0, 0.85)],
            key=lambda r: r.cost,
        )
        print(
            name,
            np.round(r.cameras[0, [0, 1, 3]], 1),
            round(r.cost, 1),
            round(np.sqrt(np.mean(r.err**2)), 2),
        )
    related(35, b)
    related(90, b, True)
    related(35, run(changes=dict(top=(53.0, 0.6)), show=False))
