"""Recheck the skyline on the athletics photograph. Python 3, no image files."""
from math import atan2, cos, radians, sin, sqrt

# Approximate facade lines on OSM ways 99904579 and 1418561773.
# Local metres east and north of 54.79 N 32.05 E.
# The far point on the right tests changes to the average bay spacing.
def marks(pitch):
    return [
        (-283, -2546, 87, 9),   # left edge below the five-window upper storey
        (-282, -2528, 240, 7),  # end of its five bays
        (-283, -2475, 609, 6),  # near corner of the railway offices
        (-283 + pitch * .36, -2475 + 8.5 * pitch, 840, 9),
    ]


def project(x, y, angle, X, Y):
    delta = atan2(X - x, Y - y) - radians(angle)
    depth = cos(delta)
    return sin(delta) / depth if depth > .5 else None


def fit(x, y, angle, targets):
    ratios = [project(x, y, angle, X, Y) for X, Y, _, _ in targets]
    if None in ratios:
        return None
    # Fit focal length with a weak preference for ordinary lenses.
    sums = [(q / scale, (u - 480) / scale)
            for q, (_, _, u, scale) in zip(ratios, targets)]
    sums.append((1 / 528, 1104 / 528))
    f = sum(q * t for q, t in sums) / sum(q * q for q, _ in sums)
    if not 389 < f < 3840:
        return None
    residuals = [f * q - t for q, t in sums]
    return sum(z * z for z in residuals), x, y, angle, f


def search(pitch, lo, hi):
    data = marks(pitch)
    trials = (fit(x, y, angle, data) for x in range(lo, hi, 4)
              for y in range(-2660, -2410, 4)
              for angle in range(260, 321))
    best = min(r for r in trials if r)
    score, x, y, angle, f = best
    refined = (fit(X, Y, a / 10, data) for X in range(x - 4, x + 5)
               if lo <= X < hi for Y in range(y - 4, y + 5)
               for a in range(10 * angle - 12, 10 * angle + 13))
    score, x, y, angle, f = min(r for r in refined if r)
    px = [round(480 + f * project(x, y, angle, X, Y)) for X, Y, _, _ in data]
    rms = sqrt(sum((p - r[2]) ** 2 for p, r in zip(px, data)) / len(px))
    print(pitch, x, y, round(angle, 1), round(f), px, round(rms, 1))


if __name__ == "__main__":
    print("pitch x y bearing focal_px projections rms_px")
    for start, stop in ((-212, -60), (0, 184)):
        for step in (4.1, 4.7, 5.1):
            search(step, start, stop)
