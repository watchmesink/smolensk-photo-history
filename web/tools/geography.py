"""Compile an ODbL vector basemap. No tiles, photographs or web requests."""
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Eighths of a pixel at zoom 17, relative to a rounded city origin.
UNIT = 2 ** 28


def project(lon, lat):
    return round(lon * UNIT / 360) - 23900000, -round(math.asinh(math.tan(math.radians(lat))) * UNIT / (2 * math.pi)) + 49000000


def points(geom):
    result = []
    for p in geom:
        if p:
            pair = project(p["lon"], p["lat"])
            if not result or pair != result[-1]:
                result.append(pair)
    return result


def pack(line):
    x, y = 0, 0
    data = []
    for a, b in line:
        data.extend((a - x, b - y))
        x, y = a, b
    return data


def rings(el):
    if el["type"] == "way":
        line = points(el["geometry"])
        return [line] if len(line) > 3 and line[0] == line[-1] else []
    result = []
    for role in ["outer", "inner"]:
        parts = [points(p["geometry"]) for p in el["members"]
                 if p.get("role") == role and p.get("geometry")]
        while parts:
            line = parts.pop()
            while line[0] != line[-1]:
                for n, part in enumerate(parts):
                    if part[0] == line[-1]:
                        line.extend(part[1:])
                    elif part[-1] == line[-1]:
                        line.extend(reversed(part[:-1]))
                    else:
                        continue
                    parts.pop(n)
                    break
                else:
                    break
            if len(line) >= 4 and line[0] == line[-1]:
                result.append(line)
    return result


def category(t):
    if t.get("building"):
        return "historic" if t.get("historic") or t.get("amenity") == "place_of_worship" or t["building"] in ("church","cathedral","chapel","castle","train_station","mosque") else "building"
    if t.get("natural") == "water" or t.get("waterway") == "riverbank":
        return "water"
    if t.get("natural") == "beach":
        return "sand"
    if t.get("landuse") in ("industrial","allotments"):
        return "zone"
    if t.get("natural") == "wood" or t.get("landuse") == "forest":
        return "forest"
    return "park"


def distance(line):
    return sum(math.dist(a, b) for a,b in zip(line,line[1:]))


def main(folder):
    water_id = 1599073
    shapes = defaultdict(list)
    streets = set()
    labels = []
    dates = []
    for name in ("areas","land","streets","houses"):
        doc = json.loads((folder / f"{name}.json").read_text())
        dates.append(doc["osm3s"]["timestamp_osm_base"])
        for obj in doc["elements"]:
            tags = obj.get("tags", {})
            if name != "areas" and obj["type"] == "relation":
                continue
            if name != "streets":
                if tags.get("waterway") in ("stream","canal","river") and tags.get("natural") != "water":
                    line = points(obj.get("geometry",[]))
                    if len(line) > 1:
                        shapes["stream"].append(pack(line))
                    continue
                group = category(tags)
                areas = rings(obj)
                if obj["id"] == water_id:
                    assert max(map(len,areas)) > 850
                if areas:
                    shapes[group].append([pack(line) for line in areas])
                continue
            if obj["type"] == "node":
                if tags.get("name"):
                    labels.append([tags["name"], *project(obj["lon"],obj["lat"])])
                continue
            line = points(obj.get("geometry",[]))
            if len(line) < 2:
                continue
            if tags.get("barrier") == "city_wall" or tags.get("historic") in ("citywalls","city_gate"):
                shapes["wall"].append(pack(line))
                continue
            rail = tags.get("railway")
            if rail in ("rail","tram","light_rail"):
                shapes["rail" if rail == "rail" else "tram"].append(pack(line))
            route = tags.get("highway","")
            if not route or tags.get("area") == "yes":
                continue
            route = route.removesuffix("_link")
            if route in ("trunk","primary"):
                kind = "main"
            elif route in ("secondary","tertiary","pedestrian"):
                kind = "street"
            elif route in ("residential","unclassified","living_street","road"):
                kind = "lane"
            elif route == "service":
                kind = "yard"
            else:
                kind = "path"
            title = tags.get("name:ru") or tags.get("name")
            if kind not in ("path","yard") and title and distance(line) > 250:
                streets.add((title,kind,len(shapes[kind])))
            shapes[kind].append(pack(line))
            if tags.get("bridge") and tags["bridge"] != "no":
                shapes["bridge"].append(pack(line))
    assert len(shapes["building"]) > 25000 and len(shapes["water"]) > 200
    print({k:len(v) for k,v in shapes.items()}, len(streets), "street labels")
    names = {"credit":"© OpenStreetMap contributors","licence":"https://www.openstreetmap.org/copyright",
             "date":min(dates)[:10],"neighborhoods":labels,"streets":sorted(streets)}
    for fn, body in [("city",dict(names, paths={k:v for k,v in shapes.items() if k != "building"})),
                     ("houses",dict(credit=names["credit"],licence=names["licence"],date=names["date"],paths={"building":shapes["building"]}))]:
        (ROOT / "data" / (fn + ".json")).write_text(json.dumps(body,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
