"""Check the roof line and distinguish the mill site from the bakery.

Run from any directory with Python 3. No network, images or dependencies.
All directions are clockwise from north. The plane is local to Smolensk.
"""
import csv
from math import atan2, cos, degrees, hypot, radians
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
SCALE = radians(1) * 6378137
EAST = SCALE * cos(radians(54.79))
HEADINGS = "N NE E SE S SW W NW".split()


def point(lat, lon):
    return (float(lon) - 32.05) * EAST, (float(lat) - 54.79) * SCALE


def polar(a, b):
    x, y = b[0] - a[0], b[1] - a[1]
    return degrees(atan2(x, y)) % 360, hypot(x, y)


def delta(theta, center):
    return abs((theta - center + 180) % 360 - 180)


def main():
    with (BASE / "pastvu.csv").open(encoding="utf-8") as file:
        pv = {int(r["cid"]): r for r in csv.DictReader(file)}
    with (BASE / "archival-scenes.csv").open(encoding="utf-8") as file:
        alb = {r["id"]: r for r in csv.DictReader(file)}
    with (BASE / "atlas.csv").open(encoding="utf-8") as file:
        atlas = {r["id"]: r for r in csv.DictReader(file)}

    def pos(row):
        return point(row["lat"], row["lon"])

    roof = pos(alb["ARC-FDW-258887"])
    tank = pos(alb["ARC-FDW-18642"])
    direction, distance = polar(roof, tank)
    print(f"Hotel to tank {direction:.1f}° / {distance:.0f} m")
    for key in ["ARC-FDW-258887", "ARC-FDW-18640"]:
        assert int(alb[key]["azimuth"]) == round(direction)
    for cid in (250215, 600060, 2061410, 297010, 1298764):
        r = pv[cid]
        bearing, _ = polar(pos(r), tank)
        print(f"P{cid} {r['direction']} / bearing to tank {bearing:.0f}°")

    # Use one of the two nearly identical SW viewpoints. A repeat at the
    # same coordinates adds no further directional information.
    assert polar(pos(pv[236115]), pos(pv[2050511]))[1] < 1
    ids = (236115, 583143, 254971, 1235406, 1742567, 246702)
    controls = [(pos(pv[i]), 45 * HEADINGS.index(pv[i]["direction"])) for i in ids]

    def count(target):
        return sum(delta(polar(a, target)[0], b) <= 22.5 for a, b in controls)

    # Look up to 100 m outside the envelope of the control points.
    xs, ys = zip(*(a for a, _ in controls))
    grid = [(x, y) for x in range(int(min(xs)) - 100, int(max(xs)) + 101)
            for y in range(int(min(ys)) - 100, int(max(ys)) + 101)
            if count((x, y)) == len(ids)]
    if not grid:
        raise ValueError("The reference sectors no longer intersect")
    x, y = [sum(t) / len(t) for t in zip(*grid)]
    print(f"Common grid points {len(grid)} near {54.79+y/SCALE:.6f}, {32.05+x/EAST:.6f}")
    print(f"Grid extent in metres {max(a for a, _ in grid)-min(a for a, _ in grid)} x "
          f"{max(b for _, b in grid)-min(b for _, b in grid)}")
    for cid, (a, b) in zip(ids, controls):
        print(f"P{cid} {b}° / to center {polar(a, (x, y))[0]:.1f}°")
    for key in ["R256608", "R256614"]:
        a = pos(atlas[key])
        print(f"{key} bakery {count(a)}/{len(ids)} sectors, {polar(a, (x, y))[1]:.0f} m from center")
    church = point(54.773322, 32.053278)  # OSM way 87246027
    print(f"P506025 to center {polar(pos(pv[506025]), (x, y))[1]:.0f} m")
    print(f"Mill area to Catholic church {polar((x, y), church)[0]:.1f}°")


if __name__ == "__main__":
    main()
