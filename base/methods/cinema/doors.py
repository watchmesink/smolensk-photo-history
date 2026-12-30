"""Test readings of the poster-covered entrance. Pure Python, no assets or network."""

from itertools import product


def facade(x, y, anchors, rise=6):
    """Project a point R -> P with vertical wall edges and a shared lintel."""
    (a, u), (b, v), (c, w) = anchors
    # A fractional linear map along a horizontal line on a vertical wall.
    g = ((v - u) * (c - b) / ((b - a) * (w - v)) - 1) / (c - a)
    den = 1 + g * (x - a)
    xp = u + (v - u) * (x - a) / (b - a) * (1 + g * (b - a)) / den
    # Use the projective denominator for vertical scale too.
    lintel = 168 + (x - 78) * 24 / 177
    yp = 101.8 + (y - lintel) * (rise / 27.5) * (1 + g * (255 - a)) / den
    return xp, yp


FOUR = ((59, 99), (255, 131.6), (290, 139.4))
THREE = ((78, 83), (255, 131.6), (290, 139.4))
REFIT = ((78, 83), (158, 95.3), (290, 139.4))
POINTS = (
    ("first visible opening, left", 78, 168),
    ("first visible opening, right", 158, 178),
    ("second opening, left", 198, 184),
    ("second opening, right", 255, 192),
    ("end of fascia", 266, 167),
    ("bracket, top", 254, 111),
    ("bracket, foot", 230, 142),
    ("lamp", 257, 131),
    ("mark on pier", 275, 204),
)


if __name__ == "__main__":
    print(f"{'R detail':30s}  P predicted with four      three     three refit")
    for label, x, y in POINTS:
        estimates = [facade(x, y, m) for m in (FOUR, THREE, REFIT)]
        print(f"{label:30s}", *(f"({a:5.1f}, {b:5.1f})" for a, b in estimates))
    print("Sensitivity to an obscured left end, two jambs and fascia height")
    trials = list(product([97, 99, 101], [131, 131.6, 132.2], [139, 139.4, 140], [5, 6, 7]))
    for label, x, y in POINTS:
        samples = [facade(x, y, ((59, a), (255, b), (290, c)), h) for a, b, c, h in trials]
        print(f"{label:30s}", *(f"{min(z):5.1f} to {max(z):5.1f}" for z in zip(*samples)))
