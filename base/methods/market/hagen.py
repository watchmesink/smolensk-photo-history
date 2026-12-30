"""Cross-check the Hagen registers, north/south bearings and approximate wall spacing."""
import csv
from math import atan2, degrees
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def inventory():
    master = {row["inventory"]: row for row in read("../../museum-index.csv")}
    hagen = read("hagen.csv")
    slides = read("slides.csv")
    assert len({r["inventory"] for r in hagen}) == len(hagen) == 47
    assert {r["inventory"].split("/")[-1] for r in hagen} == set(
        map(str, [144, 145, 146, *range(265, 307), 341, 342])
    )
    assert sorted(int(r["gallery_position"]) for r in slides) == list(range(1, 10))
    for r in hagen + slides:
        original = master[r["inventory"]]
        assert original["url"] == r["url"]
        assert original["dimensions_original"] == r["dimensions"]
        if "cited_by_pastvu" in r:
            assert r["cited_by_pastvu"] == original["cited_by_pastvu"]
            for other in r["test_within_series"].split():
                assert other in original["related_items"].split()
        else:
            assert original["catalog_ids"] == r["catalog_id"]
    print("Museum entries checked", len(hagen), len(slides))
    print("Direct citations", sum(bool(r["cited_by_pastvu"]) for r in hagen))


def angle(x, y, u, v):
    return round(degrees(atan2(u - x, v - y))) % 360


def square():
    # Meters from 54.79 N 32.05 E. Approximate fronts from the market studies
    # and OSM ways 236241768, 236241821 and 236378648.
    north = [(-52, 542), (4, 544)]
    south = [(-57, 484), (-24, 479)]
    east = [(19, 484), (75, 486)]
    arches = [(16, 543), (43, 544)]
    for cid, x, y, marks in [
        (785693, 44, 505, north),
        (785694, 11, 512, south),
        (785696, 8, 517, east),
        (793988, 28, 519, arches),
    ]:
        print(cid, "bearings to facade ends", *[angle(x, y, *m) for m in marks])


def spacing():
    # x centers of openings, y coordinates of visible grooves, both in pixels.
    for name, xs, ys in [
        ("HKV004", [212, 441], [19, 37, 54, 72, 89, 107, 125]),
        ("A0822", [211, 403, 589], [256, 270, 284, 297, 311, 323, 337]),
        ("HKR008", [146, 278, 403], [8, 18, 27, 36, 46, 55]),
        ("P-2968", [69, 212, 340, 477], [2, 12, 21, 31, 40, 49]),
    ]:
        step = mean(b - a for a, b in zip(ys, ys[1:]))
        pitch = mean(b - a for a, b in zip(xs, xs[1:]))
        print(name, "bay / groove spacing", round(pitch / step, 1))
    # Approximate visible widths of the divided portion and their separation.
    for name, centres, widths in [
        ("HKV004", [212, 441], [93, 100]),
        ("A1301", [480, 650], [63, 68]),
    ]:
        print(name, "opening / bay", round(mean(widths) / (centres[1] - centres[0]), 2))


if __name__ == "__main__":
    inventory()
    square()
    spacing()
