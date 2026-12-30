"""Check source directions on Smolyaninova Street with no network calls."""
import csv
import math
from pathlib import Path

# Local east, north in metres. © OpenStreetMap contributors, ODbL 1.0.
# https://www.openstreetmap.org/way/100978241
TRACK = [(2518.979, -643.917), (2555.581, -670.345), (2601.434, -703.451)]


def offset(point, other):
    return other[0] - point[0], other[1] - point[1]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def intersect(origin, heading, start, end):
    """Return signed range to the crossing and distance along the segment in units of its length."""
    segment = offset(start, end)
    a = offset(origin, start)
    return cross(a, segment) / cross(heading, segment), cross(a, heading) / cross(heading, segment)


def camera(record):
    a = math.radians(float(record["source_dir"]))
    return ((float(record["lon"]) - 32.05) * 64327.93,
            (float(record["lat"]) - 54.79) * 111319.66), (math.sin(a), math.cos(a))


def check():
    with Path(__file__).with_name("cards.csv").open(encoding="utf-8", newline="") as stream:
        cards = {r["transphoto_id"]: r for r in csv.DictReader(stream)}
    a, b = [camera(cards[k]) for k in ("1822939", "1822942")]
    print("Source positions, metres apart", round(math.dist(a[0], b[0]), 1))
    hits = []
    for label, (pt, h) in zip(("1822939", "1822942"), (a, b)):
        for start, end in zip(TRACK, TRACK[1:]):
            length, fraction = intersect(pt, h, start, end)
            if 0 <= fraction <= 1 and length >= 0:
                hit = (pt[0] + length * h[0], pt[1] + length * h[1])
                hits.append(hit)
                v = offset(start, end)
                dist = abs(cross(v, offset(start, pt))) / math.hypot(*v)
                print(label, "distance to track", round(dist, 1), "forward range",
                      round(length, 1), "crossing", tuple(round(x, 1) for x in hit))
    if len(hits) != 2:
        raise ValueError("Check source positions against the selected track segment")
    print("Crossings, metres apart", round(math.dist(*hits), 1))
    va, vb = intersect(a[0], a[1], b[0], (b[0][0] + b[1][0], b[0][1] + b[1][1]))
    print("Signed ranges to intersection of the two axes", round(va, 1), round(vb, 1))
    return math.dist(*hits), va, vb


if __name__ == "__main__":
    check()
