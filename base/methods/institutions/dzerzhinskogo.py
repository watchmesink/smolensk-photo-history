"""Orient RGAKFD П-2898 by the two horizontal families on its facade.

Run with Python 3 and NumPy. Points are measured on a full 827 by 569
representation of the archive view. This script uses no images or network.
"""
from math import atan2, cos, degrees, radians, sin, sqrt
import numpy as np


# Long edges of the building and returns of the stair, canopy and slabs.
front = [
    (0, 236, 64, 220),
    (73, 174, 166, 144),
    (224, 61, 298, 31),
    (302, 142, 549, 62),
    (316, 192, 548, 133),
    (315, 273, 548, 222),
    (574, 38, 714, 0),
    (368, 285, 551, 258),
    (599, 132, 827, 77),
    (100, 329, 207, 316),
    (0, 349, 55, 340),
    (314, 444, 539, 438),
    (325, 346, 580, 314),
    (666, 259, 823, 237),
]
returns = [
    (298, 31, 510, 74),
    (551, 62, 590, 70),
    (551, 132, 586, 137),
    (556, 259, 625, 264),
    (756, 96, 827, 108),
]


def fit(family, sides, height=8.5, centre=413.5, level=None):
    """Assume level vanishing line and square pixels. Use the roof for scale."""
    rows = []
    for lines, side in [(family, 0), (sides, 1)]:
        for x, y, u, v in lines:
            dx, dy = u - x, v - y
            rows.append(
                np.array([dy * (1 - side), dy * side, -dx, x * dy - y * dx])
                / np.hypot(dx, dy) ** 0.5
            )
    a = np.array(rows)
    left, right, horizon = np.linalg.lstsq(a[:, :3], a[:, 3], rcond=None)[0]
    if level is not None:
        horizon = level
        left, right = np.linalg.lstsq(a[:, :2], a[:, 3] - a[:, 2] * level, rcond=None)[
            0
        ]
    f = sqrt(-(left - centre) * (right - centre) - (horizon - 284.5) ** 2)
    # Street vector from (-372,-1209) to (-205,-1284) in local metres.
    bearing = degrees(atan2(167, -75) - atan2(centre - left, f))
    # Top and bottom of the main two-storey facade near the optical centre.
    # The roof is lower than the top of the stair. Site is now rebuilt.
    distance = height * f / (483 - 108)
    x = -333 - sin(radians(bearing)) * distance
    y = -1215 - cos(radians(bearing)) * distance
    return np.array([left, right, horizon, f, bearing, x, y])


if __name__ == "__main__":
    print("left vp, right vp, horizon, f, bearing, east, north")
    print(np.round(fit(front, returns), 1))
    trials = [fit(front, returns, h, c) for h in (7, 10) for c in (373, 454)]
    trials += [fit(front[:i] + front[i + 1 :], returns) for i in range(len(front))]
    trials += [fit(front, returns[:i] + returns[i + 1 :]) for i in range(len(returns))]
    print("Standing camera test (horizon at row 414)")
    print(np.round(fit(front, returns, level=414), 1))
    print("Sensitivity to assumptions and single edges")
    print(np.round(np.min(trials, axis=0), 1))
    print(np.round(np.max(trials, axis=0), 1))
