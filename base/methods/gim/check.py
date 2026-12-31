"""Join the State Historical Museum's own identifiers to the State Catalog."""
import argparse
import csv
import gzip
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
PARENTS = {"74154", "80787", "81292", "89430", "96309"}
COLUMNS = ["inventory", "inventory_code", "catalog_id", "section", "shm_id", "shm_url"]
EXPECTED = {"74154": 2, "80787": 2, "81292": 115, "89430": 10, "96309": 1}


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def extract(paths, codes):
    found = {}
    for path in paths:
        opener = gzip.open if path.suffix == ".gz" else open
        with opener(path, "rt", encoding="utf-8") as stream:
            for line in stream:
                # The serial alone can occur at many museums.
                if "81292/" not in line and not any(p + "/" in line for p in PARENTS):
                    continue
                r = json.loads(line)
                catalog_id = str(r.get("id"))
                if catalog_id not in codes or (r.get("museum") or {}).get("id") != 239:
                    continue
                sid = str(r["extExhibitId"])
                assert sid.isdecimal()
                row = [r["gikNumber"], r["invNumber"], catalog_id,
                       str(r["typology"]["id"]), sid, "https://catalog.shm.ru/entity/OBJECT/" + sid]
                assert catalog_id not in found or found[catalog_id] == row
                found[catalog_id] = row
    assert set(found) == codes, "Missing State Catalog IDs " + str(sorted(codes - set(found)))
    return sorted(found.values(), key=lambda row: tuple(map(int, row[0][4:].split("/"))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metadata", nargs="*", type=Path, help="Local State Catalog JSONL or JSONL.gz files")
    args = parser.parse_args()
    items = {r["catalog_id"]: r for r in read(BASE / "museum-index.csv") if r["series"] in PARENTS}
    assert Counter(r["series"] for r in items.values()) == EXPECTED
    cross = read(HERE / "identifiers.csv")
    if args.metadata:
        assert extract(args.metadata, set(items)) == [[r[k] for k in COLUMNS] for r in cross]
    assert len(cross) == len(items) == len({r["shm_id"] for r in cross})
    by_shm = {r["shm_id"]: r for r in cross}
    assert {r["catalog_id"] for r in cross} == set(items)
    for r in cross:
        ref = items[r["catalog_id"]]
        assert ref["inventory"] == r["inventory"] and ref["inventory_code"] == r["inventory_code"]
        assert r["shm_url"] in ref["bibliography"].split()
    main_series = [r for r in cross if r["inventory"].startswith("ГИМ 81292/")]
    sections = Counter(r["section"] for r in main_series)
    assert sections == {"15": 5, "16": 83, "17": 27}
    links = read(HERE / "references.csv")
    assert len(set((r["pastvu_id"], r["field"], r["shm_id"]) for r in links)) == len(links)
    cites = {(r["catalog_id"], r["pastvu_id"], r["field"]): r["relation"]
             for r in read(BASE / "museum-citations.csv")}
    joined = Counter()
    for r in links:
        obj = by_shm.get(r["shm_id"])
        assert r["pastvu_url"] == "https://pastvu.com/p/" + r["pastvu_id"]
        assert r["shm_url"] == "https://catalog.shm.ru/entity/OBJECT/" + r["shm_id"]
        if obj:
            assert r["catalog_id"] == obj["catalog_id"]
            assert cites[r["catalog_id"], r["pastvu_id"], r["field"]] == r["relation"]
            joined[r["relation"]] += 1
        else:
            assert not r["catalog_id"] and r["relation"] == "unresolved"
    assert sum(joined.values()) == 22 and len(links) == 29
    print(len(cross), "objects · 81292 sections", dict(sections))
    print(len(links), "SHM links ·", dict(joined), "·", len(links) - sum(joined.values()), "unresolved")


if __name__ == "__main__":
    main()
