"""Estimate a camera from horizontal positions in Smolensk panoramas.

Only numbers are used. Each feature has a label, OpenStreetMap type/id, east,
north in metres relative to (54.79 N, 32.05 E) and observed x in pixels.
Geometry © OpenStreetMap contributors, ODbL 1.0, https://osm.org/copyright
"""

import argparse
from itertools import product

import numpy as np
from scipy.optimize import least_squares

GROUPS = {
    "sadki": {
        "width": 491,
        "points": [
            ("zaaltarnaya", "w99413162", 987.8, -726.1, 67),
            ("avraamievskaya", "w78392612", 973.8, -556.2, 93),
            ("oryol", "w99413083", 987.8, -394.2, 111),
            ("veselukha", "w99413191", 970.1, -16.5, 190),
            ("cathedral", "w114517932", 282.2, -135.6, 405),
            ("holy_cross", "w102962024", 1236.0, 792.0, 437),
            ("belfry", "w102962024", 1213.0, 785.0, 454),
        ],
        "bounds": ([1350, 906, 185, 300], [2170, 1600, 245, 1500]),
        "starts": ([1470, 1630, 1920], [1010, 1130, 1410], [212], [700]),
        "centers": [245.5],
    },
    "rachevka": {
        "width": 500,
        "points": [
            ("oryol", "w99413083", 987.80, -394.23, 52),
            ("mast", "n1137774559", -539.24, -1007.45, 104),
            ("george", "w99250382", 653.17, -311.47, 178),
            ("pozdnyakova", "w78392602", 916.13, -211.20, 197),
            ("cathedral", "w114517932", 282.16, -135.64, 280),
            ("veselukha", "w99413191", 970.07, -16.45, 353),
        ],
        "bounds": ([1250, -1650, 200, 112], [3660, 1200, 360, 2398]),
        "starts": ([1520, 1850, 2130, 2600], [-780, -330, -185, 260], [283], [605]),
        "centers": [250],
    },
    "kazanskaya": {
        "width": 600,
        "points": [
            ("river5", "w98643197", -505.53, 20.36, 84),
            ("river7", "w237967387", -563.46, 24.51, 232),
            ("river9", "w98643143", -622.26, 42.25, 380),
            ("river11", "w237967229", -678.24, 53.18, 529),
            ("bakunina10", "w237967219", -734.45, -188.36, 455),
            ("przhevalskogo6", "w98240645", -466.09, -638.32, 30),
            ("bakunina5", "w237967372", -625.39, -287.94, 245),
        ],
        "bounds": ([-850, 245, 133, 200], [-300, 650, 230, 1750]),
        "starts": ([-640, -523, -391], [350, 440, 570], [183], [900]),
        "centers": [150, 450],
    },
}


def fit(group, points, model):
    """Return a bounded fit, choosing the best of several starting points."""
    east, north, observations = np.array([p[2:] for p in points]).T
    center = group["width"] / 2

    def residual(params):
        x, y, bearing, scale = params
        angle = np.arctan2(east - x, north - y) - np.deg2rad(bearing)
        angle = (angle + np.pi) % (2 * np.pi) - np.pi
        if model == "perspective":
            # Prevent the tangent function from fitting a backwards camera.
            angle = np.tan(np.clip(angle, -1.55, 1.55))
        return center + scale * angle - observations

    trials = (
        least_squares(residual, start, bounds=group["bounds"])
        for start in product(*group["starts"])
    )
    best = min((r for r in trials if r.success), key=lambda r: r.cost)
    x, y, bearing, scale = best.x
    offsets = (np.array(group["centers"]) - center) / scale
    if model == "perspective":
        offsets = np.arctan(offsets)
    directions = (bearing + np.rad2deg(offsets)) % 360
    return x, y, directions, best.fun, bool(np.any(best.active_mask))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("series", choices=GROUPS)
    parser.add_argument("--omit", nargs="+", default=[], metavar="LABEL")
    parser.add_argument("--leave-one-out", action="store_true")
    parser.add_argument("--detail", action="store_true")
    args = parser.parse_args()
    group = GROUPS[args.series]
    labels = {p[0] for p in group["points"]}
    if set(args.omit) - labels:
        parser.error("available labels are " + ", ".join(sorted(labels)))
    used = [p for p in group["points"] if p[0] not in args.omit]
    if len(used) - args.leave_one_out < 4:
        parser.error("each fit needs at least four points")
    print("Omitted                     Model          East    North   Bearing(s)     RMS (px)")
    for omit in [None] + (list(used) if args.leave_one_out else []):
        points = [p for p in used if p != omit]
        for model in ("angular", "perspective"):
            x, y, angles, error, on_bound = fit(group, points, model)
            rms = np.mean(error**2) ** 0.5
            removed = ",".join(p[0] for p in group["points"] if p not in points)
            directions = "/".join(f"{v:.1f}" for v in angles)
            flag = "  bound reached" if on_bound else ""
            print(
                f"{removed or '-':27} {model:11} {x:8.1f} {y:8.1f}   "
                f"{directions:14} {rms:.2f}{flag}"
            )
            if args.detail:
                for p, value in zip(points, error):
                    print(f"  {p[0]:16} {p[1]:12} {p[-1]:3} px   residual {value:+.2f} px")


if __name__ == "__main__":
    main()
