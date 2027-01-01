"""Check the two early print registers and the three provisional camera sectors."""
from geometry import atlas, bearing, delta, index, obj, pv, xy
from math import dist

sources = {
    "20362/13": ["80787/741"],
    "XII/2050": ["XII/2050", "20362/13"],
    "XII/2072": ["15494/16", "36887/55", "81292/90", "18623/8"],
}


def check_angles():
    for key, targets in sources.items():
        pin = atlas["GK" + obj[key]["catalog_id"]]
        point = xy(pin)
        values = [bearing(point, xy(obj[target])) for target in targets]
        assert pin["location_class"] == "B"
        assert max(abs(delta(float(pin["azimuth"]), x)) for x in values) < 10
        print(key, "targets", [round(v, 1) for v in values], "mapped", pin["azimuth"])
    church = xy(obj["20362/13"])
    tower = xy(obj["36887/37"])
    assert 46 < dist(church, tower) < 48
    print("Church and Veselukha", round(dist(church, tower)), "m")
    for number in ("470287", "1071861"):
        camera = xy(pv[number])
        print(number, "to tower and church",
              [round(bearing(camera, xy(obj[t])), 1) for t in sources["XII/2050"]])
    for number in ("211778", "1078114"):
        az = bearing(xy(pv[number]), xy(obj["XII/2070"]))
        assert abs(delta(225, az)) < 10
        print(number, "to southern station", round(az, 1))


def check_registers():
    via = index("museum-matches.csv", lambda r: r["catalog_id"])
    item = obj["20362/3"]["catalog_id"]
    assert via[item]["publication_id"] == "C87083372"
    assert via[item]["pastvu_url"] in obj["XII/2079"]["cited_by_pastvu"].split()
    assert "GK" + item not in atlas
    for series, total, located, in_map in [("20362", 23, 19, 16), ("XII", 33, 30, 11)]:
        group = [r for r in obj.values() if r["series"] == series]
        assert len(group) == total
        assert sum(bool(r["lat"]) for r in group) == located
        mapped = sum("GK" + r["catalog_id"] in atlas for r in group)
        assert mapped == in_map
        print(series, total, "sheets,", located, "sites,", mapped, "provisional descriptions")


if __name__ == "__main__":
    check_registers()
    check_angles()
