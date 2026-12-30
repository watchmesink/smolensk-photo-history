"""Close view of the Hotel Smolensk on a pre-existing print (Aml 648).
Run with NumPy and SciPy. No media or network access required.
"""
from math import cos, exp, log, radians, sin

import numpy as np
from scipy.optimize import least_squares


# Local metres east and north from 54.79 N, 32.05 E.
# The portico projects from the south front. Points A through D follow
# the outer corner, inner corner, street corner and step in the east wing.
# Each has an upper and lower ledge. A's upper edge is clipped in the print.
READINGS = {
    "Al": (125, 55, 1),
    "B": (322, 104, 1),
    "Bl": (324, 132, 1),
    "C": (434, 93, 1),
    "Cl": (436, 124, 1),
    "D": (652, 248, 1.5),
    "Dl": (652, 263, 1.6),
}


def position(omit=(), focal=1.32, principal=0.061, depth=5.8, height=5.0, wing=22.4):
    # Approximate facade from OSM way 239326029 and wider views.
    # Centre, direction from east, width, ledge, portico width/depth,
    # east return and thickness, then camera x, y, z, azimuth, tilt,
    # roll, log focal length and principal point.
    start = np.array(
        [
            82.4,
            -1163.3,
            -14.3,
            21.4,
            height,
            17.1,
            depth,
            wing,
            0.56,
            107,
            -1183,
            1.6,
            311,
            2,
            0,
            log(732 * focal),
            366,
            268,
        ]
    )
    sd = np.array(
        [
            0.85,
            0.90,
            1.9,
            0.66,
            0.25,
            0.42,
            0.47,
            1.1,
            0.18,
            45,
            45,
            0.45,
            29,
            12,
            3,
            0.36,
            732 * principal,
            536 * principal,
        ]
    )

    def residual(parameters):
        ox, oy, angle, width, z, awning, length, point, rim = parameters[:9]
        cx, cy, cz, az, tilt, roll, logf, u0, v0 = parameters[9:]
        a, t, b, r = map(radians, (angle, tilt, az, roll))
        corners = {
            "A": (awning / 2, -length),
            "B": (awning / 2, 0),
            "C": (width / 2, 0),
            "D": (width / 2, point),
        }
        errors = []
        for label, (u, v, weight) in READINGS.items():
            if label in omit:
                continue
            x, y = corners[label[0]]
            dx = ox + cos(a) * x - sin(a) * y - cx
            dy = oy + sin(a) * x + cos(a) * y - cy
            dz = z - (rim if label.endswith("l") else 0) - cz
            across = dx * cos(b) - dy * sin(b)
            along = dx * sin(b) + dy * cos(b)
            down = along * sin(t) - dz * cos(t)
            scale = exp(logf) / max(along * cos(t) + dz * sin(t), 1)
            px = u0 + scale * (across * cos(r) - down * sin(r))
            py = v0 + scale * (down * cos(r) + across * sin(r))
            errors.extend(((px - u) / (5.856 * weight), (py - v) / (5.856 * weight)))
        return np.r_[errors, (parameters - start) / sd]

    result = least_squares(residual, start, x_scale=sd, loss="soft_l1", f_scale=2)
    if not result.success:
        raise RuntimeError(result.message)
    x, y, _, azimuth = result.x[9:13]
    return np.array([x, y, azimuth % 360])


if __name__ == "__main__":
    base = position()
    print("Setting, easting, northing, bearing, displacement in metres")
    for test in (
        {},
        {"omit": ("D", "Dl")},
        {"omit": ("Al",)},
        {"focal": 0.82},
        {"focal": 1.77},
        {"principal": 0.15},
        {"depth": 4.5},
        {"height": 5.5},
        {"wing": 16},
        {"wing": 29},
    ):
        p = position(**test)
        print(test, *p.round(1), round(float(np.linalg.norm((p - base)[:2])), 1))
