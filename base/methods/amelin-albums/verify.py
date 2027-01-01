"""Cross-check published references offline. No web requests or media access."""
import csv
from collections import Counter
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def link(post):
    return f"https://forum.smolensk.ws/viewtopic.php?p={post}#p{post}"


def main():
    pv = {r["cid"]: r for r in read(BASE / "pastvu.csv")}
    groups = {i: r["id"] for r in read(BASE / "atlas.csv")
              for i in r["member_ids"].split()}
    archive = {r["id"]: r for r in read(BASE / "archival-scenes.csv") if r["issue"] == "55"}
    refs = read(HERE / "citations.csv")
    assert len({r["cid"] for r in refs}) == len(refs)
    types = Counter()
    posts = Counter()
    for r in refs:
        source = pv[r["cid"]]
        assert "P" + r["cid"] in groups
        assert r["pastvu_url"] == source["url"]
        assert r["forum_url"] == link(r["post"])
        assert (r["year_from"], r["year_to"]) == (source["year_from"], source["year_to"])
        assert bool(r["position"]) == (r["evidence"] in {"inline_pastvu", "post_and_caption"})
        types[r["evidence"]] += 1
        posts[r["post"]] += 1
    print(len(refs), "PastVu records", dict(types))
    print("Forum posts", dict(posts))
    slots = read(HERE / "mpei.csv")
    assert [int(r["position"]) for r in slots] == list(range(1, 31))
    for i, r in enumerate(slots):
        batch, index = divmod(i, 10)
        assert r["post"] == ("8175450", "8175460", "8175463")[batch]
        assert int(r["within_post"]) == index + 1
        assert re.fullmatch(r"[a-z0-9]+", r["filename_stem"])
        if r["archive_id"]:
            assert archive[r["archive_id"]]["url"] == link(r["post"])
        if r["evidence"] == "paired":
            assert r["reply_url"] == link(8176061)
    assert slots[18]["filename_stem"] != slots[21]["filename_stem"]
    assert slots[28]["reply_url"] == link(8177139)
    print(len(slots), "MPEI slots", len(archive), "provisional locations")


if __name__ == "__main__":
    main()
