"""Audit the #47 catalogue decisions, bearings and address comparisons offline."""
import csv
import math
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def rows(name):
    with name.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def xy(row):
    return float(row["lon"]) * 64327.92596, float(row["lat"]) * 111319.6577


def offset(point, site):
    x, y = xy(point)
    a, b = xy(site)
    return x - a, y - b


def azimuth(x, y):
    return math.degrees(math.atan2(x, y)) % 360


items = {r["series"] + "/" + r["item"]: r for r in rows(BASE / "museum-index.csv") if r["issue"] == "47"}
docs = {r["catalog_id"]: r for r in rows(BASE / "documented.csv")}
atlas = {r["id"]: r for r in rows(BASE / "atlas.csv")}
past = {"P" + r["cid"]: r for r in rows(BASE / "pastvu.csv")}
membership = {mid: r["id"] for r in atlas.values() for mid in r["member_ids"].split()}
review = rows(HERE / "review.csv")
assert len(review) == len(items) == 162
assert set(items) == {row["item"] for row in review}
counts = Counter(r["status"] for r in review)
assert counts == dict(mapped=53, credit=28, original=1, other_view=1, compare=67, no_site=11, exclude=1)
assert Counter(r["material"] for r in review) == {"film": 119, "glass negative": 11, "paper": 32}
mapped = set()
checks = set()
bearings = 0
for r in review:
    k, mid = r["item"], r["map_id"]
    obj = items[k]
    code = obj["catalog_id"]
    assert code == r["catalog_id"] and r["assessment"].strip(), k
    tech = obj["technique_original"]
    expected = "glass negative" if "стекло" in tech else "film" if "пленка" in tech else "paper"
    assert expected == r["material"], k
    links = set(r["compare_item"].split())
    assert k not in links and links <= set(items), k
    checked = set(r["checked_pastvu"].split())
    assert checked <= past.keys(), k
    checks |= checked
    for url in r["sources"].split():
        u = urlsplit(url)
        assert u.scheme == "https" and u.hostname and not u.hostname.endswith("old-smolensk.ru"), k
    state = r["status"]
    assert bool(r["label_ru"]) == (state == "mapped"), k
    assert (code in docs) == (state == "mapped"), k
    assert bool(mid) == (state in ("mapped", "credit", "original")), k
    if mid:
        assert mid in atlas and mid not in mapped, k
        mapped.add(mid)
    if state == "mapped":
        d = docs[code]
        point = atlas[mid]
        assert mid == "GK" + code and point["url"] == obj["url"], k
        assert point["origin"] == "documented" and not r["cited_pastvu"], k
        assert d["checked_pastvu"] == r["checked_pastvu"], k
        assert d["comparison"] == r["assessment"], k
        x, y = offset(point, obj)
        if d["location_class"] == "C":
            assert not point["azimuth"] and math.hypot(x, y) < 0.15, k
        else:
            assert d["location_class"] == "B" and int(d["radius_m"]) > 0, k
            assert abs(x - int(d["offset_east_m"])) < 0.12 and abs(y - int(d["offset_north_m"])) < 0.12, k
            diff = (azimuth(-x, -y) - float(point["azimuth"]) + 180) % 360 - 180
            assert abs(diff) < 1 and point["azimuth"] == d["azimuth"], k
            bearings += 1
    elif state in ("credit", "original", "other_view"):
        p = r["cited_pastvu"]
        if state == "credit":
            assert past[p]["url"] == obj["cited_by_pastvu"], k
        else:
            assert state == obj["description_role"] and past[p]["url"] == obj["mentioned_by_pastvu"], k
        if mid:
            assert membership[p] == mid and atlas[mid]["origin"] == "pastvu", k
    elif state == "compare":
        assert links and obj["location_status"] == "scene", k
    elif state == "no_site":
        assert obj["location_status"] in ("place_pending", "street_only"), k
    else:
        assert k == "1478/17219" and obj["location_status"] == "check_medium", k

assert len(mapped) == 82 and bearings == 11

# Local metre coordinates of the three tower centres (OSM ways 99413162,
# 78392612, 99413083). Coordinates relative to the gate, rounded to the metre.
def tower_order(p):
    x, y = offset(past[p], items["5871/195"])
    return [round(azimuth(a - x, b - y)) for a, b in ((14, -170), (0, 0), (14, 162))]


angles = tower_order("P1367053")
assert angles == sorted(angles) and angles[-1] - angles[0] < 60
assert round(math.hypot(*offset(past["P784258"], past["P916929"]))) in range(149, 153)
assert 1430 < math.hypot(*offset(past["P837426"], items["79/40"])) < 1470
# Western bearing on PastVu vs the current line of Zapolny Lane.
x, y = offset(past["P1525433"], {"lat": 54.79, "lon": 32.05})
assert past["P1525433"]["direction"].lower() == "w"
assert 165 < 808 - x < 190
print(f"{len(items)} items, {len(mapped)} groups, {bearings} estimated directions, {len(checks)} PastVu comparisons")
print("Field-side tower bearings at P1367053", angles)
