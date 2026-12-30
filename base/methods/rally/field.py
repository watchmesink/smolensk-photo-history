"""Test the eastward view on the old parade ground, using only plain text and Python.

Coordinates in metres east and north from 54.79 N, 32.05 E.
Outline vertices from OpenStreetMap contributors (ODbL), rounded to decimetres.
The numerical predictions use the earlier catalog position as a fixed hypothesis.
"""
import math
from statistics import median

# NW and SW corners of the west wall (OSM way 237967215).
WALL = [(-542.1, -725.4), (-541.9, -743.6)]
# End of the 12A courtyard wing. The northern projection starts part way
# along the building. Include both edges of the wall and the stair projection.
BACK = [(-492.3, -734.6), (-491.9, -750.0), (-479.1, -728.4)]
# Outer bounds for alternative buildings. These are sight lines in plan.
OTHERS = {
    "Przhevalskogo 9": [
        (-542.9, -680.0), (-542.6, -717.0), (-527.7, -716.9), (-474.2, -699.4)
    ],
    "Oktyabrskoy Revolyutsii 4": [
        (-408.4, -731.9), (-393.8, -732.1), (-392.5, -790.0), (-401.3, -794.9)
    ],
    "Karla Marksa 14": [
        (-541.2, -777.7), (-541.0, -805.5), (-491.8, -805.0), (-492.0, -787.3)
    ],
}
BASE = -634, -744, 83
# Crop of leaf 93. Columns from the left. The light edge is poorly defined.
FACADE = 47, 120
SILHOUETTE = 90, 140


def predictor(pose=BASE, ends=FACADE):
    """Fit scale and crop to the two near corners, with a level camera."""
    x, y, bearing = pose
    a = math.radians(bearing)

    def slope(point):
        dx, dy = point[0] - x, point[1] - y
        depth = dx * math.sin(a) + dy * math.cos(a)
        return (dx * math.cos(a) - dy * math.sin(a)) / depth

    left, right = map(slope, WALL)
    f = (ends[1] - ends[0]) / (right - left)
    origin = ends[0] - f * left
    return lambda p: origin + f * slope(p), f, origin


def extent(pose, points=BACK, ends=FACADE):
    proj, f, origin = predictor(pose, ends)
    span = [proj(x) for x in points]
    return min(span), max(span), f, origin


def sweep():
    # Test plausible changes in the original field position. Keep the
    # bearing fixed, discarding principal points too far from the crop.
    seen = []
    for x in range(-675, -579):
        for y in range(-772, -703):
            lo, hi, f, crop = extent((x, y, BASE[2]))
            if abs(crop - 86) > 24:
                continue
            if max(abs(lo - SILHOUETTE[0]), abs(hi - SILHOUETTE[1])) <= 5:
                seen.append((x, y))
    for label, series in zip(("East", "North"), zip(*seen)):
        print(label, "grid min / median / max", min(series), median(series), max(series))
    return seen


def main():
    print("Fixed hypothesis", BASE, "observed columns", SILHOUETTE)
    print("Alternative".ljust(33), "Left   Right    f     crop center")
    for title, pts in [("12A with northern projection", BACK),
                       ("12A west face only", BACK[:2]), *OTHERS.items()]:
        print(f"{title:33}", "%5.1f  %6.1f  %6.1f  %6.1f" % extent(BASE, pts))
    for dx, dy, da in [(-20, 0, 0), (20, 0, 0), (0, 10, 0), (0, -10, 0),
                       (0, 0, 6), (0, 0, -6)]:
        pose = tuple(a + b for a, b in zip(BASE, (dx, dy, da)))
        print(f"{str(pose):33}", "%5.1f  %6.1f  %6.1f  %6.1f" % extent(pose))
    print("Grid points retained", len(sweep()))
    for name, pos in [("Adamini", (-656.2, -744.2)), ("Eagles", (-174.1, -1216.9))]:
        print(name, "camera to monument, m", round(math.dist(BASE[:2], pos), 1))


if __name__ == "__main__":
    main()
