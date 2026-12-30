"""Directional controls for the Duma and north-bank tower hypotheses.
No web access or imaging libraries. Run from any working directory.
"""
from csv import DictReader
from math import atan2, cos, degrees, radians, sin, tan
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
# Distances in meters east and north from 54.79 N, 32.05 E.
SITES = {
    "Duma": (-123, -1064),
    "Third district": (-99, 1018),
    "Hillside": (-167, 1187),
    "Veselukha": (970, -16),
}
TARGETS = {
    "Ascension": (-39, -593),
    "Dormition": (287, -131),
    "Pozdnyakova": (916, -211),
    "Oryol": (988, -394),
    "Nicholas": (63, 345),
    "Street": (69, 1019),
}


def bearing(site, target):
    return degrees(atan2(target[0] - site[0], target[1] - site[1])) % 360


def delta(a, b):
    """Signed angle to b from a, with positive offsets to the right."""
    return (b - a + 180) % 360 - 180


def degrees_by_name(site):
    return {k: bearing(site, v) for k, v in TARGETS.items()}


def baseline(site):
    # Estimate the horizontal extent of a short frontage along the street.
    x, y = TARGETS["Street"]
    p = [(x - v * sin(radians(3)), y + v * cos(radians(3))) for v in (30, 7)]
    a, b = [bearing(site, z) for z in p]
    width = abs(delta(a, b))
    return width, 60 / 255 / (2 * tan(radians(width / 2)))


def check_register():
    def read(name):
        with name.open(encoding="utf-8-sig") as f:
            return list(DictReader(f))

    rows = read(HERE / "views.csv")
    pairs = {(r["pastvu"], r["external_id"], r["url"]) for r in read(BASE / "overlap.csv")
             if r["check"] == "reviewed"}
    joined = {frozenset([r["url_a"], r["url_b"]]) for r in read(BASE / "pastvu-pairs.csv")
              if r["relation"] == "composite"}
    assert len(rows) == len({r["external_id"] for r in rows}) == 27
    assert len({r["pastvu"] for r in rows}) == 11
    for r in rows:
        assert (r["pastvu"], r["external_id"], r["publication"]) in pairs
        if r["card"]:
            assert frozenset([r["pastvu"], r["two_view_panorama"]]) in joined
    for i in range(1, 7):
        group = [r for r in rows if r["card"] == str(i)]
        assert len(group) == 3 and len({r["pastvu"] for r in group}) == 1
    print(len(rows), "publication links checked, including all six source cards")


def main():
    check_register()
    for name, site in SITES.items():
        b = degrees_by_name(site)
        print(name)
        print("  " + "  ".join(f"{key} {v:.1f}" for key, v in b.items()))
        c = b["Dormition"]
        print("  Offsets", *(f"{key} {delta(c, b[key]):+.1f}"
                              for key in ("Ascension", "Pozdnyakova", "Oryol", "Nicholas")))
        span, fw = baseline(site)
        print(f"  Frontage {span:.2f} degrees, centered focal length about {fw:.1f} frame widths")
    for name in ("Duma", "Third district"):
        # Check if modest shifts of the proposed cameras reverse the landmark order.
        x, y = SITES[name]
        grid = [degrees_by_name((x + dx, y + dy))
                for dx in range(-20, 21, 5) for dy in range(-20, 21, 5)]
        for label in ("Ascension", "Pozdnyakova", "Oryol", "Nicholas"):
            q = [delta(b["Dormition"], b[label]) for b in grid]
            print(f"{name} {label} relative to Dormition {min(q):+.1f} to {max(q):+.1f} degrees")


if __name__ == "__main__":
    main()
