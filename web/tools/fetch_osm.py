"""Fetch only OpenStreetMap objects and coordinates for the local vector basemap."""
import argparse
import json
from pathlib import Path
import time

import requests

QUERIES = {
    "areas": """relation[natural~"^(water|wood)$"];relation[waterway=riverbank];relation[leisure=park];relation[landuse=forest];relation[building];""",
    "land": """way[landuse~"^(forest|grass|cemetery|recreation_ground|allotments|meadow|industrial|orchard|village_green)$"];
    way[natural~"^(wood|water|grassland|scrub|wetland|beach|heath)$"];
    way[leisure~"^(park|stadium|pitch|garden|nature_reserve|recreation_ground|common)$"];
    way[waterway~"^(river|stream|canal|riverbank)$"];
    relation[natural~"^(water|wood)$"];relation[waterway=riverbank];relation[leisure=park];relation[landuse=forest];""",
    "streets": """way[highway]["highway"!~"^(proposed|construction|raceway|corridor|elevator)$"];
    way[railway~"^(rail|tram|light_rail)$"];way[barrier=city_wall];
    way[historic~"^(citywalls|city_gate|castle|fort|tower|ruins)$"];way[bridge];
    node[place~"^(suburb|neighbourhood|quarter|hamlet)$"];""",
    "houses": """way[building][building!~"^(garage|garages|shed|hut|roof|greenhouse|carport|construction|ruins|barn)$"];
    relation[building];""",
}
AREA = "54.718,31.803,54.844,32.161"


def query(name, directory, endpoint):
    directory.mkdir(exist_ok=True, parents=True)
    file = directory / (name + ".json")
    if file.exists():
        return
    kind = "body" if name == "areas" else "tags"
    q = f"[out:json][timeout:150][bbox:{AREA}];({QUERIES[name]});out {kind} geom;"
    with requests.get(endpoint, params={"data":q}, timeout=180, stream=True,
                      headers={"Accept":"application/json","User-Agent":"SmolenskPhotoHistory/1.0 (github.com/watchmesink/smolensk-photo-history, OSM vectors)"}) as res:
        print(name, res.status_code, res.headers.get("Content-Type"), flush=True)
        res.raise_for_status()
        assert "json" in res.headers.get("Content-Type", "")
        result = res.json()
        if result.get("remark"):
            raise ValueError(result["remark"][:250])
        assert len(result["elements"]) > 50
        print(result["osm3s"]["timestamp_osm_base"],len(result["elements"]),flush=True)
        file.write_text(json.dumps(result,ensure_ascii=False,separators=(",",":")),encoding="utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory",type=Path)
    cli.add_argument("--endpoint",default="https://overpass-api.de/api/interpreter")
    params = cli.parse_args()
    for part in QUERIES:
        if (params.directory / (part + ".json")).is_file():
            continue
        query(part, params.directory, params.endpoint)
        if part != "houses":
            time.sleep(2)
