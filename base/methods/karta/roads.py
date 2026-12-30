"""Directional screen for the road in KARTA OK_0260_118. No imagery required."""
import itertools
from math import atan2, cos, sin, radians, degrees


def ground(uv, f, depression, roll):
    x, y = uv[0] - 389.5, uv[1] - 265.5
    a = radians(roll)
    u = cos(a) * x + sin(a) * y
    v = -sin(a) * x + cos(a) * y
    b = radians(depression)
    h = f * sin(b) + v * cos(b)
    if h <= 0:
        raise ValueError
    return (u / h, (f * cos(b) - v * sin(b)) / h)


def direction(segment, f, depression, roll, heading=157.5):
    (x, y), (X, Y) = [ground(q, f, depression, roll) for q in segment]
    return (heading + degrees(atan2(X - x, Y - y))) % 360


def bearing(start, finish):
    return degrees(atan2(finish[0] - start[0], finish[1] - start[1])) % 360


# Local axes east and north in metres, origin 54.79 N, 32.05 E.
# Road chords use modern OSM endpoints. See quarters.md for attribution.
# Bearings use the top direction of the picture as a conditional heading.
# A flat-ground intersection is accepted only for rays below the horizon.
if __name__ == "__main__":
    lines = {
        "access": ((147, 423), (449, 282)),
        "beyond": ((449, 282), (585, 231)),
        "far edge": ((256, 161), (745, 161)),
        "field": ((89, 369), (224, 301)),
        "path": ((142, 424), (575, 375)),
    }
    for key, segment in lines.items():
        values = []
        for f, d, r in itertools.product(
            (530, 779, 1120), (15, 23, 31, 39), (-8, -5, -2, 1)
        ):
            try:
                ground((20, 90), f, d, r)
                ground((760, 20), f, d, r)
                values.append(direction(segment, f, d, r))
            except ValueError:
                pass
        print(
            key,
            len(values),
            round(min(values), 1),
            round(direction(segment, 779, 23, -5), 1),
            round(max(values), 1),
        )
    for k, start, finish in [
        ("Krasnoborskaya", (-9156, 1089), (-8808, -231)),
        ("Lesnaya", (-10171, 706), (-9873, -334)),
        ("highway", (-6420, -18), (-10619, -400)),
        ("Dachnaya", (-8356, -189), (-8887, -649)),
        ("northern path", (-9905, -35), (-10433, -383)),
        ("rail near camp", (-8570, -575), (-10423, -1144)),
    ]:
        print(k, round(bearing(start, finish), 1))
