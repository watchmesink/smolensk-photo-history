"""Two-view check for the courtyard at 28 Krupskoy Street (NumPy and SciPy).
Uses only measurements. Run without arguments, no external data required.
Disturbances of the assumed geometry and camera settings are deliberate.
"""
import numpy as np
from scipy.optimize import least_squares


# Local grid, metres east and north from 54.79 N, 32.05 E.
# The lateral axis follows the long side of OSM way 99788737.
# Nominal values and scales for weakly constrained dimensions, in metres
# except for the angle in degrees. The rear wing is on the NW end.
BUILDING = {
    "east": (658.6, 0.89),
    "north": (-2398.95, 0.89),
    "angle": (117.32, 0.42),
    "height": (19.8, 1.3),
    "rear": (18.0, 1.4),
    "tower": (25.6, 1.75),
    "setback": (0.9, 1.2),
    "width": (18.7, 0.7),
    "floor": (3.88, 0.37),
    "window": (7.85, 1.2),
    "portal": (11.9, 1.4),
    "lintel": (8.0, 1.1),
    "depth": (10.0, 1.5),
    "wing": (23.0, 1.4),
    "return_width": (8.5, 1.2),
}


def controls(
    east,
    north,
    angle,
    height,
    rear,
    tower,
    setback,
    width,
    floor,
    window,
    portal,
    lintel,
    depth,
    wing,
    return_width,
):
    sn, cs = np.sin(np.radians(angle)), np.cos(np.radians(angle))

    def point(dx, dy, z):
        return east + dx * cs - dy * sn, north + dx * sn + dy * cs, z

    ridge = rear - setback
    row = height - 2.85
    return {
        "topR": point(width / 2, ridge, tower),
        "topL": point(-width / 2, ridge, tower),
        "topN": point(-width / 2, ridge - depth, tower),
        "roofL": point(-window, rear, height),
        "midL": point(-window, rear, row),
        "midR": point(window, rear, row),
        "midL2": point(-window, rear, row - floor),
        "midR2": point(window, rear, row - floor),
        "midL3": point(-window, rear, row - 2 * floor),
        "dw": point(-portal, rear, lintel),
        "de": point(portal, rear, lintel),
        "dwb": point(-portal, rear, 0),
        "deb": point(portal, rear, 0),
        "wr": point(66, rear + wing, height + 2),
        "wi": point(66 - return_width, rear + wing, height + 2),
        "in1": point(66 - return_width, rear, height),
    }


# Pixel offsets from top left in a 505 px wide working copy.
# The last number scales down the weight of an uncertain mark.
WINTER = {
    "topR": (209, 47, 1),
    "topL": (319, 37, 1),
    "topN": (350, 50, 1),
    "roofL": (307, 71, 1.5),
    "midL": (314, 102, 1),
    "midR": (220, 106, 1),
    "midL2": (314, 132, 1),
    "midR2": (220, 135, 1),
    "midL3": (314, 160, 1),
    "dw": (360, 170, 2),
    "dwb": (360, 233, 2),
    "in1": (8, 94, 2),
}
SMOKE = {
    "wr": (60, 113, 1),
    "wi": (105, 114, 1),
    "topR": (329, 97, 1),
    "topL": (423, 97, 1),
    "midR": (337, 145, 1),
    "midR2": (337, 166, 1),
    "de": (300, 188, 2),
    "deb": (300, 248, 2),
}


def project(camera, points):
    x, y, z, yaw, up, roll, logf, cx, cy = camera
    yaw, up, roll = np.radians([yaw, up, roll])
    dx, dy, dz = (points - [x, y, z]).T
    right = dx * np.cos(yaw) - dy * np.sin(yaw)
    along = dx * np.sin(yaw) + dy * np.cos(yaw)
    down = along * np.sin(up) - dz * np.cos(up)
    depth = along * np.cos(up) + dz * np.sin(up)
    f = np.exp(logf) / np.maximum(depth, 1.0)
    return np.c_[
        cx + f * (right * np.cos(roll) - down * np.sin(roll)),
        cy + f * (right * np.sin(roll) + down * np.cos(roll)),
    ]


def solve(omit=(), focal=1.32, loosen=1):
    center = [v for v, _ in BUILDING.values()]
    scales = [s * loosen for _, s in BUILDING.values()]
    # Nominal x, y, height, azimuth, tilt, roll, log f, image center.
    center.extend([585, -2490, 1.6, 40, 10, 0, np.log(505 * focal), 252.5, 162])
    center.extend([450, -2439, 10, 85, 10, 0, np.log(505 * 1.85), 252.5, 168.5])
    for h, s, sh in [(324, 38, 1.5), (337, 60, 5)]:
        scales.extend([s, s, sh, 29, 12, 3, 0.36, 0.061 * 505, 0.061 * h])
    n = len(BUILDING)
    marks = []
    for view in (WINTER, SMOKE):
        keys = [name for name in view if name not in omit]
        marks.append((keys, np.array([view[k] for k in keys])))

    def errors(x):
        world = controls(*x[:n])
        r = [(x - center) / scales]
        for (keys, uv), camera in zip(marks, x[n:].reshape(2, 9)):
            prediction = project(camera, np.array([world[k] for k in keys]))
            r.append(((prediction - uv[:, :2]) / (5.05 * uv[:, 2:])).ravel())
        return np.concatenate(r)

    result = least_squares(
        errors, center, x_scale=scales, loss="soft_l1", f_scale=2, ftol=1.0e-7
    )
    if not result.success:
        raise RuntimeError(result.message)
    return result.x[n:].reshape(2, 9)[:, [0, 1, 3]]


def main():
    baseline = solve()
    for name, (x, y, az) in zip(["A1103", "P365956"], baseline):
        print(f"{name}  E {x:.1f}  N {y:.1f}  azimuth {az:.1f}")
    print("Position change in metres       A1103 P365956")
    for case, kwargs in [
        ("Exclude NW wing", dict(omit={"in1", "wr", "wi"})),
        ("Exclude portals", dict(omit={"dw", "dwb", "de", "deb"})),
        ("Exclude tower side", dict(omit={"topN"})),
        ("Longer focal prior", dict(focal=2.1)),
        ("Shorter focal prior", dict(focal=0.82)),
        ("Loosen building scales 1.8x", dict(loosen=1.8)),
    ]:
        shift = np.linalg.norm((solve(**kwargs) - baseline)[:, :2], axis=1)
        print(f"{case:30s} {shift[0]:5.1f} {shift[1]:7.1f}")


if __name__ == "__main__":
    main()
