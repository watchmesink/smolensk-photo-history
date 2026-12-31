"""Reproduce the 36887 screening and tower angles from text and vector controls."""
import csv
from collections import Counter
from math import atan2, cos, degrees, hypot, radians
from pathlib import Path


BASE = Path(__file__).resolve().parents[2]


def rows(name):
    with (BASE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def measurements():
    # OSM way centres in decimal degrees, as in the table in README.md.
    lat, lon = 54.7799882, 32.0437208
    for target, y, x in [
        ("98345067", 54.7805887, 32.0418664),
        ("98345068", 54.7812544, 32.0400219),
        ("98345074", 54.7797555, 32.0449972),
        ("78357369", 54.7786101, 32.0449122),
        ("109930776", 54.7780354, 32.0445306),
    ]:
        north = (y - lat) * 111300
        east = (x - lon) * 111300 * cos(radians(lat))
        yield target, degrees(atan2(east, north)) % 360, hypot(east, north)


def main():
    indexed = {int(r["item"]): r for r in rows("museum-index.csv") if r["series"] == "36887"}
    assert set(indexed) == set(range(1, 91))
    doc = {r["catalog_id"]: r for r in rows("documented.csv")}
    pins = {k: doc[v["catalog_id"]] for k, v in indexed.items() if v["catalog_id"] in doc}
    print(Counter(r["location_status"] for r in indexed.values()))
    print("Selected", len(pins), sorted(pins))
    assert indexed[19]["cited_by_pastvu"] == "https://pastvu.com/p/789188" and 19 not in pins
    assert all(indexed[k]["location_status"] == "scene" for k in pins)
    assert not set(range(77, 84)) & pins.keys()
    for i in [49, 51, 53, 55]:
        assert (indexed[i]["lat"], indexed[i]["lon"]) == ("54.779988", "32.043721")
    angles = []
    for way, az, distance in measurements():
        print(f"OSM w{way}   {az:5.1f}°   {distance:5.1f} m")
        angles.append(az)
    assert round(sum(angles[:2]) / 2) == int(pins[51]["azimuth"])
    assert round(angles[2]) == int(pins[53]["azimuth"])
    assert pins[49]["azimuth"] == ""
    assert pins[51]["radius_m"] == pins[53]["radius_m"] == "10"


if __name__ == "__main__":
    main()
