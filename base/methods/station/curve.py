"""Directional check on A1441. Uses approximate observations without image files."""
import numpy as np
from scipy.optimize import least_squares

from geometry import project

# Image columns in a 790 by 516 grid. Omit the turnout at the left of the print.
rows = np.array([497, 449, 405, 360, 321, 284, 259, 244, 234, 227])
columns = np.array(
    [
        [164, 479],
        [160, 422],
        [158, 369],
        [156, 319],
        [155, 275],
        [156, 236],
        [161, 213],
        [167, 205],
        [179, 205],
        [196, 212],
    ]
)


# Track points start close to the camera. Estimate x at each observed y.
# Positive curvature bends towards the photographer's right as distance increases.
def check(radius=None, f0=945.0, trim=0):
    distance = np.geomspace(2, 220, 800)

    def sample(p):
        x, h, yaw, pitch, roll, logf, k = p
        cam = np.array([x, 0, h, yaw, pitch, roll, logf, 395, 258])
        c = np.tile(cam, (len(distance), 1))
        out = []
        for offset in (-0.77, 0.77):
            # Circular arc about (1/k, 0). sinc is well behaved for a straight line.
            a = distance * k
            u = 0.5 * k * (distance * np.sinc(a / (2 * np.pi))) ** 2 + offset * np.cos(
                a
            )
            v = distance * np.sinc(a / np.pi) - offset * np.sin(a)
            X, Y = project(c, np.c_[u, v, v * 0]).T
            out.append(np.interp(rows, Y[::-1], X[::-1]))
        return np.array(out).T

    curve = 0.0015 if radius is None else 0 if radius == 0 else 1 / radius
    start = np.array([-0.7, 1.55, 14.0, -2, 0, np.log(f0), curve])
    sig = np.array([1.0, 0.33, 12, 6, 2, 0.28, 0.002])
    n = len(rows) - trim

    def error(p):
        return np.r_[((sample(p)[:n] - columns[:n]) / 3).ravel(), (p - start) / sig]

    initial = start.copy()
    initial[0:5] = [-0.67, 1.46, 15.2, -3.0, 0]
    if radius is None:
        p = least_squares(error, initial, x_scale=sig).x
    else:

        def fixed(q):
            return np.r_[q, start[6]]

        p = fixed(
            least_squares(lambda q: error(fixed(q)), initial[:6], x_scale=sig[:6]).x
        )
    rmse = np.sqrt(np.mean((sample(p)[:n] - columns[:n]) ** 2))
    print(
        "%4s  %3d  %2d   %5.2f   %5.1f   %4d    %.4f   %.2f"
        % (
            radius or ("free" if radius is None else "line"),
            f0,
            n,
            p[1],
            p[2],
            np.exp(p[5]),
            p[-1],
            rmse,
        )
    )
    return p


def mapped_arc():
    # Selected modern centreline from OSM way 23255433.
    # Local metres east and north from 54.79 N, 32.05 E.
    points = np.array(
        [
            [-2883.3, 701.7],
            [-2789.6, 757.6],
            [-2726.5, 787.4],
            [-2689.2, 801.1],
            [-2647.7, 815.3],
            [-2603.3, 827.1],
            [-2562.4, 835.5],
            [-2522.5, 842.0],
            [-2474.9, 847.1],
        ]
    )

    def residual(p):
        return np.linalg.norm(points - p[:2], axis=1) - p[2]

    cx, cy, radius = least_squares(residual, [-2420, 24, 810]).x
    tangent = np.degrees(np.arctan2(cx + 2742, 786 - cy))
    print("Approximate centre and radius", np.round([cx, cy, radius], 1))
    print("Approximate eastbound tangent", round(90 - tangent, 1))
    line = np.vstack([np.polyval(np.polyfit(rows, x, 1), rows) for x in columns.T]).T
    print(
        "Lower bound for any two straight lines, px",
        round(np.sqrt(np.mean((line - columns) ** 2)), 2),
    )


if __name__ == "__main__":
    mapped_arc()
    print("test  f0 rows  height yaw   focal  bend     RMS")
    for test in (None, 0, -827, 827, 1000):
        check(test)
    for f0 in (690.0, 1250.0):
        check(f0=f0)
    check(trim=2)
