"""How far beyond the city limits are the modern controls for 'North'?
All coordinates are longitude, latitude. Read only the repository boundary.
"""
import json
from math import hypot
from pathlib import Path


def local(p):
    return ((p[0] - 32.05) * 64327.92596, (p[1] - 54.79) * 111319.6577)


def difference(a, b):
    return a[0] - b[0], a[1] - b[1]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def junction(a, b, c, d):
    ab, cd = difference(b, a), difference(d, c)
    t = cross(difference(c, a), cd) / cross(ab, cd)
    u = cross(difference(c, a), ab) / cross(ab, cd)
    assert 0 <= t <= 1 and 0 <= u <= 1
    return a[0] + t * ab[0], a[1] + t * ab[1]


def segment_distance(q, a, b):
    ux, uy = difference(q, a)
    dx, dy = difference(b, a)
    t = (ux * dx + uy * dy) / (dx * dx + dy * dy or 1)
    s = min(1.0, max(0.0, t))
    return hypot(ux - s * dx, uy - s * dy)


def check(p, rings):
    q = local(p)
    inside = False
    best = float("inf")
    for ring in rings:
        assert ring[0] == ring[-1]
        for a, b in zip(ring, ring[1:]):
            best = min(best, segment_distance(q, a, b))
            if (a[1] > q[1]) != (b[1] > q[1]):
                fraction = (q[1] - a[1]) / (b[1] - a[1])
                if q[0] < a[0] + fraction * (b[0] - a[0]):
                    inside = not inside
    return "inside" if inside else "outside", round(best)


def main():
    # OSM ways 36371071 and 36375840, segments at the crossing.
    center = junction(
        (32.0275223, 54.8709509),
        (32.0275216, 54.8719329),
        (32.0253979, 54.8710028),
        (32.0299306, 54.8721895),
    )
    controls = {
        "road crossing": center,
        "Lipuny 1741071019": (32.009403, 54.870728),
        "Pechersk 691735773": (32.0303218, 54.8558015),
        "Pechersk 2650329364": (32.029133, 54.862118),
    }
    source = Path(__file__).resolve().parents[2] / "city.geojson"
    geom = json.loads(source.read_text(encoding="utf-8"))["geometry"]
    assert geom["type"] == "Polygon"
    rings = [[local(v) for v in ring] for ring in geom["coordinates"]]
    for name, p in controls.items():
        side, dist = check(p, rings)
        print(f"{name:23s} {p[1]:.6f} {p[0]:.6f}  {side} by {dist} m")


if __name__ == "__main__":
    main()
