"""Audit СОМ 14392 and the named 1919 comparison set, offline.
Optionally pass the Commons API metadata response as the only argument.
"""
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def ranges(numbers):
    answer = []
    for n in numbers:
        if answer and answer[-1][1] + 1 == n:
            answer[-1][1] = n
        else:
            answer.append([n, n])
    return ", ".join(str(a) if a == b else f"{a}–{b}" for a, b in answer)


def audit(response=None):
    raw = rows(HERE / "inventory.csv")
    by_item = {int(r["item"]): r for r in raw}
    assert len(raw) == len(by_item) == 128
    indexed = {
        int(r["item"]): r
        for r in rows(BASE / "museum-index.csv")
        if r["series"] == "14392"
    }
    assert {n for n, r in by_item.items() if r["in_index"] == "true"} == set(indexed)
    for n, r in indexed.items():
        for key in ("catalog_id", "register_id", "url"):
            assert r[key] == by_item[n][key], (n, key)
    act = [r for r in raw if r["act_original"] == "№ 1579 от 15.02.1963"]
    assert {r["acquisition_original"] for r in act} == {"Попова Н.И."}
    assert sorted(int(r["external_id"]) for r in act) == list(range(125520, 125536))
    dated = [r for r in raw if "1919" in r["date_original"]]
    assert len(dated) == 14 and all(r in act for r in dated)
    house = rows(HERE / "house.csv")
    assert [int(r["item"]) for r in house] == [8, 9, 10, 11]
    for r in house:
        target = indexed[int(r["item"])]
        assert (
            target["catalog_id"] == r["catalog_id"]
            and r["url"] in target["bibliography"].split()
        )
    if response:
        pages = json.loads(Path(response).read_text())["query"]["pages"]
        for r in house:
            info = next(t for t in pages if str(t["pageid"]) == r["commons_id"])[
                "imageinfo"
            ]
            version = next(t for t in info if t["timestamp"] == r["timestamp"])
            assert "14392/" + r["item"] + "." in version["comment"]
            for key, source in (
                ("width", "width"),
                ("height", "height"),
                ("bytes", "size"),
                ("file_sha1", "sha1"),
            ):
                assert str(version[source]) == r[key], (r["item"], key)
    pv = {r["cid"]: r for r in rows(BASE / "pastvu.csv")}
    controls = rows(HERE / "petrov.csv")
    assert len(controls) == len({r["pastvu_id"] for r in controls}) == 45
    for r in controls:
        card = pv[r["pastvu_id"]]
        assert r["url"] == card["url"] and r["title_original"] == card["title"]
        assert card["year_from"] == card["year_to"] == r["year"] == "1919"
        assert r["author_original"] == "Н.С. Петров"
    print(
        len(raw),
        "records,",
        len(indexed),
        "in the city research index,",
        len(act),
        "in act 1579,",
        len(dated),
        "dated 1919",
    )
    print(
        "Gaps through highest observed suffix",
        max(by_item),
        ranges(sorted(set(range(1, max(by_item) + 1)) - set(by_item))),
    )
    print(len(controls), "comparisons in PastVu,", len(house), "Commons references")
    if response:
        print("All four Commons upload references match.")


if __name__ == "__main__":
    audit(*sys.argv[1:])
