"""Offline test of the Bubleika prints and Dzerzhinskogo Street, 1943.
Run from the project root. Numerical inputs only. NumPy and SciPy.
"""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import rays
import building
import bubleika as tower


def parallax():
    # Coordinates on two 600-pixel-wide displays. The PastVu file is smaller.
    r = np.array(
        [
            [279, 144],
            [303, 137],
            [353, 136],
            [314, 129],
            [335, 174],
            [226, 154],
            [359, 123],
            [380, 103],
            [450, 141],
            [485, 130],
            [584, 119],
        ]
    )
    p = np.array(
        [
            [176, 248],
            [205, 243],
            [248, 244],
            [215, 236],
            [232, 285],
            [106, 240],
            [250, 207],
            [274, 190],
            [344, 239],
            [378, 231],
            [475, 221],
        ]
    )
    # The last six points mark the left stack band, the base and upper step
    # of the central chimney, two jambs, then the right aperture head.
    # Right edge of the large foreground limb in P1418407, x sampled by y.
    edge = np.array([[0, 184], [50, 145], [101, 100], [132, 61], [160, 27], [186, 8]])
    test = np.array([[265, 17], [242, 50], [218, 85]])
    for tag, use in [
        ("tower", slice(5)),
        ("brickwork", slice(5, None)),
        ("joint", slice(None)),
    ]:
        for flip in (1, -1):
            a = (r[:, 0] * flip + 1j * r[:, 1])[use]
            b = (p[:, 0] + 1j * p[:, 1])[use]
            q = np.stack([a, np.ones_like(a)], axis=1)
            u, t = np.linalg.lstsq(q, b, rcond=None)[0]
            dev = np.abs(b - u * a - t)
            projected = u * (flip * test[:, 0] + 1j * test[:, 1]) + t
            dx = projected.real - np.interp(projected.imag, edge[:, 0], edge[:, 1])
            print(
                tag,
                flip,
                "rms",
                round(np.sqrt(np.mean(dev**2)), 2),
                "dx",
                np.round(dx, 1),
            )


def offset(point):
    # Signed perpendicular distance from the local modern centerline
    x, y = point
    return 0.903 * ((y + 1146.7) + 0.476 * (x + 503.7))


# Measured near the bases of trees and poles on the south side. Use the
# straight row beyond the front corner. The most distant bases are indistinct.
bases = [
    [(143, 299), (179, 300), (298, 316), (357, 325), (402, 331), (533, 346)],
    [(228, 282), (264, 285), (407, 302), (481, 309), (542, 317)],
]


def check_row():
    print("South row. Median signed offsets for base heights -0.5, 0, +0.5 m")
    for title, opts in [
        ("reference", {}),
        ("omit wings", dict(omit=["C", "D", "G", "L"])),
        ("omit corner", dict(omit=["A", "A1", "B"])),
        ("omit balcony", dict(omit=["Q", "R"])),
        ("parallel", dict(changes={"rot": (-25.45, 0.65)})),
    ]:
        model = building.run(show=False, **opts)
        for tag, cam, marks in zip(model.data, model.cameras, bases):
            d = rays(np.tile(cam, (len(marks), 1)), *np.array(marks).T)
            assert np.all(d[:, 2] < 0)
            medians = []
            for height in [-0.5, 0.0, 0.5]:
                ground = cam[:2] + (height - cam[2]) * d[:, :2] / d[:, 2:3]
                medians.append(np.median([offset(pt) for pt in ground]))
            print(title, tag, np.round(medians, 1))


def scenarios():
    base = None
    for label, opts in [
        ("12 m", {}),
        ("0 m", dict(road=(0.0, 5.0))),
        ("6 m", dict(road=(6.0, 5.0))),
        ("15 m", dict(road=(15.0, 5.0))),
        ("18 m", dict(road=(18.0, 5.0))),
        ("21 m", dict(road=(21.0, 5.0))),
        ("no road", dict(road=None)),
        ("independent", dict(road=None, pair=0.0)),
        ("omit PastVu pair", dict(views=tower.views[:2] + tower.views[3:])),
        ("no slots", dict(omit=["s" + str(i) for i in range(5)])),
        ("narrow tower", dict(changes={"w": (6.62, 0.29)})),
        ("wider tower", dict(changes={"w": (7.85, 0.29)})),
    ]:
        result = tower.run(**opts, show=False)
        camera, sd, _ = result.data["R264316"]
        if base is None:
            base = camera[:2].copy()
            print(len(result.data), "views,", len(result.err), "observations.")
            print("model           east   north    yaw   move  major-axis sd")
            assert len(result.err) == 171
        delta = np.linalg.norm(camera[:2] - base)
        print(
            f"{label:16} {camera[0]:6.1f} {camera[1]:7.1f} {camera[3]:6.1f} {delta:6.1f} {sd:6.1f}"
        )
        assert np.isfinite(camera).all()


if __name__ == "__main__":
    parallax()
    check_row()
    scenarios()
