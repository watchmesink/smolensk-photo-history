"""Cross-check the early surveys with source IDs and test the proposed bearings."""
import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def rows(name):
    with name.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def xy(row):
    return (float(row["lon"]) - 32.05) * 64327.92596, (float(row["lat"]) - 54.79) * 111319.6577


def az(camera, subject):
    return math.degrees(math.atan2(subject[0] - camera[0], subject[1] - camera[1])) % 360


def order(camera, first, second):
    """Signed shift moving from the first to the second subject. Positive is right."""
    return (az(camera, second) - az(camera, first) + 180) % 360 - 180


def residuals(gate):
    a, b, c = gate["matrix"]
    for x, y, u, v in gate["points"]:
        def dot(t):
            return t[0]*x + t[1]*y + t[2]
        yield math.hypot(dot(a)/dot(c) - u, dot(b)/dot(c) - v)


def check_survey():
    review = rows(HERE / "review.csv")
    atlas = {r["id"]: r for r in rows(BASE / "atlas.csv")}
    cards = {"P"+r["cid"]: r for r in rows(BASE / "pastvu.csv")}
    doc = {r["catalog_id"]: r for r in rows(BASE / "documented.csv")}
    items = {r["series"] + "/" + r["item"]: r for r in rows(BASE / "museum-index.csv") if r["issue"] == "46"}
    assert len(review) == len(items) == 81 and set(items) == {r["item"] for r in review}
    assert Counter(r["status"] for r in review) == dict(description=44, credit=8, mentioned=1, compare=7, hold=21)
    n = 0
    for row in review:
        item, code = items[row["item"]], row["catalog_id"]
        assert item["catalog_id"] == code and row["assessment"]
        if row["compare_item"]:
            assert row["compare_item"] in items
        if row["status"] in {"compare", "hold"}:
            assert not row["map_id"] and code not in doc
            continue
        group = atlas[row["map_id"]]
        if row["pastvu"]:
            assert row["pastvu"] in group["member_ids"].split()
            field = "cited_by_pastvu" if row["status"] == "credit" else "mentioned_by_pastvu"
            assert cards[row["pastvu"]]["url"] in item[field].split()
            assert code not in doc
            continue
        entry = doc[code]
        assert group["id"] == "GK" + code and row["label_ru"]
        dates = row["catalog_years"] or "1901-1950"
        assert [int(entry["year_from"]), int(entry["year_to"])] == [int(dates[:4]), int(dates[-4:])]
        if entry["location_class"] == "C":
            assert not group["azimuth"]
        else:
            assert entry["location_class"] == "B"
            error = (az(xy(group), xy(item)) - int(entry["azimuth"]) + 180) % 360 - 180
            assert abs(error) < 2, code
            n += 1
    assert n == 12
    album = rows(HERE / "album.csv")
    assert len({r["map_id"] for r in album}) == 15
    for row in album:
        assert row["pastvu"] in atlas[row["map_id"]]["member_ids"].split()
        assert row["title_original"] == cards[row["pastvu"]]["title"]
        assert row["year_reported"] == "1888" and row["source_url"].endswith("016316633/")
    gate = json.loads((HERE / "gate.json").read_text())
    assert {gate["a"], gate["b"]} == set(atlas["P785359"]["member_ids"].split())
    assert len(gate["points"]) == 135 and len(set(gate["similarity"])) == 120
    assert sum(d < 2 for d in residuals(gate)) == 128
    vesel, poz, eagle = (970, -17), (916, -211), (988, -394)
    avraam, zaalt = (974, -556), (988, -726)
    assert order(xy(cards["P1023924"]), eagle, poz) > 0
    south = xy(atlas["GK7793928"])
    assert order(south, vesel, poz) > 0
    for c in ("P531253", "P370600"):
        assert order(xy(cards[c]), vesel, poz) < 0
    assert order(xy(cards["P1367053"]), avraam, zaalt) < 0
    assert order(xy(cards["P784273"]), avraam, zaalt) > 0
    assert order(xy(atlas["GK7793933"]), (-822, 713), (-793, 715)) > 0
    centre = xy(atlas["GK9541503"])
    church = xy(items["5073/53"])
    assert math.dist(centre, xy(atlas["O861055850008"])) < 2
    assert math.dist(centre, xy(cards["P367395"])) < 36
    return n, round(az(centre, church)), round(math.dist(centre, church)), [round(az(south, t)) for t in (vesel, poz)]


if __name__ == "__main__":
    n, bearing, distance, sides = check_survey()
    print("Estimated positions:", n)
    print("Smyadyn to St Michael:", bearing, "degrees,", distance, "m")
    print("Veselukha and Pozdnyakova:", sides)
