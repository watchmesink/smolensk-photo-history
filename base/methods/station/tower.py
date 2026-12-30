"""Test the two proposed locations of A1359 against a tower on the skyline."""
import numpy as np
from scipy.optimize import least_squares

from geometry import local, project


def trial(x, y, length=5.1, angle=5, twist=4, shift=0, width=13.25, top=42.0):
    # The tank faces towards negative local x. The road runs a little north of east.
    def features(orientation):
        t = local(x, y, orientation)
        b = local(396.9, 558.3, twist)
        w = width / 2
        e = 0.78 * w
        return np.array(
            [
                t(-length * 0.5, -1.02, 0.38),
                t(-length * 0.5, 1.02, 0.38),
                t(length * 0.5, -1.02, 0.71),
                t(-0.65, 0, 2.26),
                b(-e, e, top),
                b(e, -e, top),
                b(-w, w, top - 7),
                b(w, -w, top - 7),
            ]
        )

    target = np.array(
        [
            [507, 396],
            [495, 385],
            [664, 389],
            [554, 339],
            [902, 94],
            [944, 94],
            [896, 115],
            [951, 115],
        ]
    )
    weights = np.array([4, 5, 5, 6, 3, 3, 4, 4])

    def image(p, xyz):
        return project(np.tile(p[:9], (len(xyz), 1)), xyz)

    def errors(p):
        return image(p, features(p[9])) - target

    # Kerb on far side. Compare slope independently of assumed street width.
    def edge(p):
        a = local(x, y, angle)
        l, r = image(p, np.array([a(-15, 9.5, 0), a(16, 9.5, 0)]))
        return (r[1] - l[1]) / (r[0] - l[0])

    guess = np.array([x - 15, y - 28, 6, 24.0, -6.0, 0, np.log(1020.0), 479, 310, -10])
    sigma = np.array([24, 21, 3.0, 25.0, 10.0, 1.5, 0.42, 55, 60, 25])

    def residual(p):
        return np.r_[
            (errors(p) / weights[:, None]).ravel(),
            (edge(p) + 0.096 + shift) / 0.019,
            (p - guess) / sigma,
        ]

    sol = least_squares(residual, guess, x_scale=sigma)
    p = sol.x
    # Forecast the SW corner of the upper two tiers and test an assumed
    # 16 m church roof at (60, 336). None of these marks enters the fit.
    b = local(396.9, 558.3, twist)
    w = width / 2
    tr = image(p, np.array([b(-w * 0.78, -w * 0.78, top - 3), b(-w, -w, top - 14)]))
    cn = image(p, np.array([(43, 334, 14), (60, 336, 16), (73, 338, 15)]))
    print(
        "%3d  %.2f  %6.1f %5.1f %5.1f %4.1f %4.1f  %.1f  %.1f   %5.1f %4.1f"
        % (x, sol.cost, *p[:4], p[9], *tr[:, 0], *cn[1])
    )
    return p


if __name__ == "__main__":
    print("Tank E  cost   cam E  cam N    h   yaw   axis  corner x2    church uv")
    for kw in (
        {},
        {"width": 12.5},
        {"width": 14},
        {"twist": 2},
        {"twist": 6},
        {"angle": 2},
        {"angle": 9},
        {"shift": -0.02},
        {"top": 38},
        {"top": 46},
        {"length": 4.8},
        {"length": 5.4},
    ):
        print(kw)
        trial(124, 294, **kw)
        trial(21, 285, **kw)
