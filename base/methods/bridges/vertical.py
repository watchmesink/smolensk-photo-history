"""Check the river bend in the marked aerial without using the image."""
from math import hypot, sqrt, cos, sin, atan2, radians

# Rounded metric offsets east and north from 54.79 N 32.05 E.
# River centreline from OSM way 173016321. Keep enough line past the field.
RIVER = [
    (-1311, 395), (-1261, 407), (-1213, 413), (-1159, 409), (-1110, 399),
    (-1081, 390), (-1050, 375), (-1019, 350), (-935, 265),
    (-912, 246), (-853, 218), (-810, 201), (-735, 186), (-686, 174),
    (-584, 164), (-480, 161), (-443, 162), (-205, 166), (-83, 172),
    (64, 179), (149, 185), (281, 199), (336, 208), (421, 229)
]

# The bridge endpoints are averages across the two carriageways today.
# Coordinates for Iron Bridge refer to the current crossing at the same site.
SITES = {
    "Dzerzhinsky": ((-867, 318), (-891, 152)),
    "Iron": ((-13, 245), (10, 97))
}
# The two apparent breaks in the pale approach roads in a square 229 px crop.
TOP = (121, 55)
BOTTOM = (88, 170)
# Approximate midpoints between the visible banks. First across near-horizontal
# slices at the bend, then on vertical slices beyond the damaged road.
WATER = [(27, 1), (42, 18), (54, 36), (70, 55), (82, 72),
         (143, 133), (167, 144), (193, 153), (219, 162)]


def dist(x, y, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)
    t = min(1.0, max(0.0, t))
    return hypot(x - a[0] - t * dx, y - a[1] - t * dy)


def check(name, reverse=False, scale=1, twist=0, step=0):
    a, b = SITES[name]
    if reverse:
        a, b = b, a
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    hx, hy = (TOP[0] + BOTTOM[0]) / 2, (TOP[1] + BOTTOM[1]) / 2
    ux, uy = a[0] - b[0], a[1] - b[1]
    vx, vy = TOP[0] - BOTTOM[0], BOTTOM[1] - TOP[1]
    factor = scale * hypot(ux, uy) / hypot(vx, vy)
    angle = atan2(uy, ux) - atan2(vy, vx) + radians(twist)
    distances = []
    for px, py in WATER:
        dx, dy = (px - hx) * factor, (hy - py) * factor
        x = mx + cos(angle) * dx - sin(angle) * dy + step * ux / hypot(ux, uy)
        y = my + sin(angle) * dx + cos(angle) * dy + step * uy / hypot(ux, uy)
        distances.append(min(dist(x, y, u, v) for u, v in zip(RIVER, RIVER[1:])))
    return sqrt(sum(z * z for z in distances) / len(distances)), distances


if __name__ == "__main__":
    for name in SITES:
        for reverse in [False, True]:
            rms, distances = check(name, reverse)
            trials = [check(name, reverse, s, a, t)[0] for s in [0.85, 1, 1.15]
                      for a in [-4, 0, 4] for t in [-20, 0, 20]]
            print(name, "top south" if reverse else "top north",
                  "RMS in metres", round(rms, 1),
                  "range", round(min(trials), 1), round(max(trials), 1))
            print("  absolute offsets", [round(z, 1) for z in distances])

    wins = 0
    for s in [0.85, 1, 1.15]:
        for twist in [-4, 0, 4]:
            for shift in [-20, 0, 20]:
                losses = [check(name, reverse, s, twist, shift)[0]
                          for name in SITES for reverse in [False, True]]
                wins += losses[0] < min(losses[1:])
    print("Dzerzhinsky with north near the top ranks first in", wins, "of 27 tests")
