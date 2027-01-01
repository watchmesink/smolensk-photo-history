"""Reproduce the skyline and directional checks from repository tables, offline."""
from pathlib import Path
import math
import csv

BASE = Path(__file__).resolve().parents[2]


def index(table, key):
    with (BASE / table).open(encoding="utf-8", newline="") as src:
        return {key(row): row for row in csv.DictReader(src)}


pv = index("pastvu.csv", lambda r: r["cid"])
obj = index("museum-index.csv", lambda r: r["series"] + "/" + r["item"])
atlas = index("atlas.csv", lambda r: r["id"])


def xy(row):
    return ((float(row["lon"]) - 32.05) * 64328, (float(row["lat"]) - 54.79) * 111319)


def bearing(start, end):
    return math.degrees(math.atan2(end[0] - start[0], end[1] - start[1])) % 360


def delta(view, landmark):
    return (landmark - view + 180) % 360 - 180


def photo(no):
    return xy(obj["21425/" + str(no)])


def check_skyline():
    elijah = xy(atlas["O816964423192"])
    adamini = photo(23)
    for cid in ("825178", "1371822", "1014691", "387952", "232724", "482682"):
        observer = xy(pv[cid])
        az = bearing(observer, adamini)
        gap = delta(az, bearing(observer, elijah))
        corners = [
            delta(az, bearing(observer, (elijah[0] + dx, elijah[1] + dy)))
            for dx in (-45, 45) for dy in (-45, 45)
        ]
        if cid in {"825178", "1371822", "1014691"}:
            assert -30 < min(corners) <= max(corners) < 0
        elif cid == "387952":
            assert min(corners) > 0
        else:
            assert all(abs(offset) > 90 for offset in corners)
        print(cid, f"monument {az:.1f}, church offset {gap:+.1f}, corners {min(corners):+.1f}..{max(corners):+.1f}")


def check_camera():
    # The former St Tikhon church stands at Pyatnitskaya Tower, OSM way 98240636.
    tikhon = (-160, 53)
    for n, targets, tolerance in [
        (2, [tikhon, photo(1)], 2),
        (3, [photo(8)], 3),
        (27, [photo(8)], 1),
        (28, [photo(28)], 1),
        (33, [photo(1)], 1)
    ]:
        card = atlas["GK" + obj["21425/" + str(n)]["catalog_id"]]
        values = [bearing(xy(card), point) for point in targets]
        assert abs(delta(sum(values) / len(values), float(card["azimuth"]))) <= tolerance
        print("21425/" + str(n), "calculated", [round(v, 1) for v in values], "mapped", card["azimuth"])


if __name__ == "__main__":
    check_skyline()
    check_camera()
