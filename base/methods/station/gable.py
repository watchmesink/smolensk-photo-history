"""Two platform photographs. Pixel positions run from the top left.
Local metres east and north from 54.79 N, 32.05 E. Heights relative to
the churchyard. The ruin, platform and railway positions are estimates.
"""
import numpy as np
from geometry import fit, local, project

priors = dict(
    axis=(4.1, 1.0),
    bx=(-36.4, 0.62),
    vx=(-17.4, 1.3),
    ph=(32.2, 1.6),
    vh=(39.0, 1.9),
    bh=(38.7, 1.9),
    roof=(11.3, 1.1),
    rx=(-890.0, 40.0),
    ry=(761.0, 26.0),
    facing=(0.0, 32.0),
    half=(6.3, 2.1),
    ridge=(3.1, 0.84),
    off=(2.0, 1.6),
    gap=(3.0, 1.0),
    top=(14.7, 1.85),
)
for j in range(7):
    for key, uncertainty in [("u", 0.7), ("v", 1.3), ("z", 0.72)]:
        priors[key + str(j)] = (0.0, uncertainty)


def model(
    axis, bx, vx, ph, vh, bh, roof, rx, ry, facing, half, ridge, off, gap, top, **d
):
    g = local(-793.0, 714.9, axis)
    h = local(rx, ry, facing)
    return dict(
        P=g(0, 0, ph),
        V=g(vx, 0, vh),
        B=g(bx, 0, bh),
        Bm=g(bx, 0, bh - 11.3),
        Vm=g(vx, 0, vh - 10.55),
        Pm=g(0, 0, ph - 9.13),
        A=h(0, 0, roof + ridge),
        E=h(0, half, roof),
        W=h(0, -half, roof),
        W0=h(0, -half, 0.75),
        E0=h(0, half, 0.75),
        **{
            "C"
            + str(i): h(
                off + gap * i + d["u" + str(i)], d["v" + str(i)], top + d["z" + str(i)]
            )
            for i in range(7)
        }
    )


views = [
    (
        "A0294",
        485,
        623,
        -954,
        851,
        141,
        "P:168,265 Pm:168,285 V:198,242 Vm:198,269 B:231,238 Bm:231,268 "
        "A:363,284 W:388,304,1.6 C0:343,278 C1:333,281 C2:327,280 C3:313,281 C4:303,284 C5:294,280 C6:281,285",
        dict(f=0.85, sy=12.0, sx=40.0, h0=3.65, sh=1.6),
    ),
    (
        "A0777",
        485,
        324,
        -923,
        850,
        170,
        "B:11,100 Bm:11,131 A:143,135 W:180,163 W0:180,219,2 E:104,159,1.5 "
        "C0:123,131 C1:111,135 C2:102,134 C3:88,136 C4:76,141 C5:65,133 C6:48,141",
        dict(f=1.04, sy=15.0, sx=43.0, h0=3.45, sh=1.65),
    ),
]
# Lines on the platform edges, rails and the standing row of tank cars.
lines = [
    [
        (40, 390, 442, 455),
        (40, 401, 442, 479),
        (40, 414, 442, 509),
        (39, 470, 297, 588),
        (37, 547, 94, 584),
        (43, 368, 440, 406),
    ],
    [(31, 248, 386, 257), (49, 262, 468, 286), (110, 297, 327, 320)],
]


def run(view=views, rail=91.4, weight=1.0, skip=(), **kwargs):
    def extra(p, cameras):
        out = []
        for i, c in enumerate(cameras):
            if i in skip:
                continue
            a = np.radians(rail - 180.0)
            if np.cos(a - np.radians(c[3])) < 0:
                a += np.pi
            van = project(
                c[None, :], np.array([[np.sin(a) * 1.0e6, np.cos(a) * 1.0e6, 0.0]])
            )[0]
            for x1, y1, x2, y2 in lines[i]:
                dx, dy = van - [x1, y1]
                err = ((x2 - x1) * dy - (y2 - y1) * dx) / max(1.0, np.hypot(dx, dy))
                out.append(err / ((2.35 if i == 0 else 4.0) * weight))
        return np.array(out)

    extra.last_cameras = 2
    return fit(
        priors,
        model,
        view,
        extra=extra,
        noise=0.004,
        roll=2.0,
        pitch=2.0,
        sp=7.0,
        az=19.0,
        **kwargs
    )


if __name__ == "__main__":
    b = run()
    print("Gable axis", np.round([b.par[k] for k in ("rx", "ry", "facing", "half")], 1))
    for name, args in [
        ("no rail lines", dict(skip=(0, 1))),
        ("no A0777 rails", dict(skip=(1,))),
        ("track at 87", dict(rail=87.0)),
        ("track at 96", dict(rail=96.0)),
        ("no chimney tops", dict(omit=["C" + str(i) for i in range(7)])),
        (
            "no spire in A0777",
            dict(
                view=[
                    views[0],
                    (*views[1][:-2], views[1][-2].split(" ", 2)[2], views[1][-1]),
                ]
            ),
        ),
        ("shorter spire", dict(changes={"bh": (36.0, 0.3)})),
        ("ruin further east", dict(changes={"rx": (-890.0, 6.0)})),
        ("no gable", dict(omit=["W", "A", "E", "W0"])),
    ]:
        s = run(show=False, **args)
        print(name, np.round(s.cameras[:, [0, 1, 3]], 1), "cost", round(s.cost, 1))
        if name == "no spire in A0777":
            print(
                "Steeple tip predicted, then measured",
                project(s.cameras[1:2], s.pts["B"][None, :]).round(1),
                (11, 100),
            )
    uv = np.array(
        [
            [343, 278],
            [333, 281],
            [327, 280],
            [313, 281],
            [303, 284],
            [294, 280],
            [281, 285],
        ]
    )
    vv = np.array(
        [[123, 131], [111, 135], [102, 134], [88, 136], [76, 141], [65, 133], [48, 141]]
    )

    # Withhold one stack at a time from the two-dimensional similarity.
    def design(points):
        return np.array(
            [row for x, y in points for row in ([x, -y, 1, 0], [y, x, 0, 1])]
        )

    def predict(points, mask):
        return (
            design(points)
            @ np.linalg.lstsq(design(uv[mask]), vv[mask].ravel(), rcond=None)[0]
        ).reshape(-1, 2)

    hold = [
        np.linalg.norm(predict([uv[i]], np.arange(7) != i)[0] - vv[i]) for i in range(7)
    ]
    print("Seven stack residuals", np.round(hold, 1))
    print(
        "Building then steeple, predicted",
        predict([[363, 284], [231, 238]], slice(None)).round(1),
    )
    print("Building then steeple, measured", [[143, 135], [11, 100]])
