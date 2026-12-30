"""Audit the river register and project two skyline hypotheses, with no network access.

Local x and y in metres east and north from 54.79 N, 32.05 E.
Control points rounded from OpenStreetMap contributors (ODbL).
"""
import csv
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
# Left to right in a 1,000-unit copy of the 1966 panorama.
TOWER = (970, -16)  # Veselukha, way 99413191
CHURCH = (1236, 791)  # east part of Holy Cross, way 102962024
CHECKS = {
    "cathedral": (282, -136),  # way 114517932
    "mast": (-539, -1008),  # node 1137774559
    "No.3": (1359, 572),  # way 237150628
    "long block": (1385, 589),  # way 110151332
    "station area": (1316, 541),  # way 237150420
}


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def audit():
    items = read(HERE / "albums.csv")
    museum = {r["catalog_id"]: r for r in read(BASE / "museum-index.csv")}
    pv = {"P" + r["cid"] for r in read(BASE / "pastvu.csv")}
    pub = {r["publication_id"]: r["photo_id"] for r in read(BASE / "publications.csv")}
    print("Album item counts")
    for group, n in (("early", 31), ("floods", 23), ("transport", 42)):
        rows = [r for r in items if r["album"] == group]
        assert sorted(int(r["item"]) for r in rows) == list(range(1, n + 1))
        print(group, dict(Counter(r["result"] for r in rows)))
    assert len(items) == len({r["publication_id"] for r in items}) == 96
    for r in items:
        pid = r["publication_id"]
        hits = r["pastvu_ids"].split()
        assert r["url"].endswith("/" + pid[1:]) and set(hits) <= pv, pid
        assert r["result"] in {"pastvu", "catalog", "outside", "other", "unknown"}
        assert bool(hits) == (r["result"] == "pastvu")
        assert bool(r["catalog_id"]) == (r["result"] == "catalog")
        if r["catalog_id"]:
            assert pub[pid] == r["catalog_id"], pid
    mrows = read(HERE / "museum.csv")
    assert len({r["catalog_id"] for r in mrows}) == len(mrows) == 17
    for r in mrows:
        root = museum[r["catalog_id"]]
        for field in ("inventory", "url", "title_original", "date_original"):
            assert r[field] == root[field]
    print("Museum descriptions", len(mrows))


def bearing(camera, point):
    return math.atan2(point[0] - camera[0], point[1] - camera[1]) % math.tau


def predict(camera, heading, focal, center, point):
    return center + focal * math.tan(bearing(camera, point) - heading)


def project(camera, start=266, end=966):
    """Two-point calibration with the principal point at the crop center."""
    left, right = bearing(camera, TOWER), bearing(camera, CHURCH)
    lo, hi = left, right
    for _ in range(50):
        mid = (lo + hi) / 2
        if (500 - start) * math.tan(right - mid) < (500 - end) * math.tan(left - mid):
            hi = mid
        else:
            lo = mid
    heading = (lo + hi) / 2
    f = (end - 500) / math.tan(right - heading)
    points = [predict(camera, heading, f, 500, p) for p in CHECKS.values()]
    return math.degrees(heading), f, points


def sweep():
    print("\nFlood, normalized width 1000")
    print("E N bearing focal", *CHECKS, sep=" | ")
    # Straight interpolation through the river bend (way 173016321).
    # In flood the boat may be well off this line.
    for x in (1610, 1700, 1780, 1850):
        for shift in (-25, 0, 25):
            y = round(714 + (x - 1436) * 0.785) + shift
            heading, f, xs = project((x, y))
            print(x, y, round(heading, 1), round(f), *map(round, xs))
    # Central bridge. Look at changes in scale and pier spacing. These
    # are trial spans along the east face, not surveyed 1950s pier centers.
    print("\nSteamer, normalized width 430")
    gates = [(118, 80), (108, 80), (83, 80)]  # Dnieper Gate, way 98240611
    for x, y, deg, f, start, end in [(205, 224, 229.5, 618, 99, 145),
                                     (241, 233, 239.7, 502, 143, 197)]:
        pts = gates + [(19 - (v - 98) * 0.157, v) for v in (start, end)]
        projected = [predict((x, y), math.radians(deg), f, 215, p) for p in pts]
        print(x, y, deg, "gate / bridge", *map(round, projected))


if __name__ == "__main__":
    audit()
    sweep()
