"""Audit the post inventory and the comparison sites with no network access."""
from collections import Counter
import csv
from pathlib import Path

here = Path(__file__).resolve().parent


def read(p):
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    rows = read(here / "register.csv")
    ids = {int(r["attachment_id"]): r for r in rows}
    assert len(rows) == len(ids) == 170
    pv = {
        "https://pastvu.com/p/" + p["cid"] for p in read(here.parents[1] / "pastvu.csv")
    }
    for r in rows:
        post = r["post_id"]
        link = r["post_url"]
        assert link.startswith(
            "https://www.forum-der-wehrmacht.de/index.php?thread/" + r["thread"] + "-"
        )
        assert link.endswith(f"/&postID={post}#post{post}")
        assert r["format"] in {"bmp", "jpg", "jpeg"}
        assert r["subject_and_check"].strip()
        names = (
            "comparison_site",
            "reference_lat",
            "reference_lon",
            "osm_reference",
            "pastvu_checks",
        )
        assert len({bool(r[key]) for key in names}) == 1
        if r["comparison_site"]:
            assert r["evidence"] not in (
                "unknown",
                "plan",
                "other_city",
                "reference",
                "sequence",
                "yard",
            )
            assert 54.74 < float(r["reference_lat"]) < 54.83
            assert 32.0 < float(r["reference_lon"]) < 32.1
            assert r["osm_reference"].startswith("https://www.openstreetmap.org/way/")
            assert set(r["pastvu_checks"].split()) <= pv
    for thread, counts in [
        (22193, (31, 87, 45)),
        (78404, (7, 35, 7)),
        (53989, (5, 48, 18)),
    ]:
        batch = [t for t in rows if int(t["thread"]) == thread]
        result = (
            len(set(t["post_id"] for t in batch)),
            len(batch),
            sum(bool(t["comparison_site"]) for t in batch),
        )
        assert result == counts, (thread, result)
        print(thread, *result)
    assert ids[18779]["evidence"] == "other_city"
    assert ids[18664]["displayed_size"] == ids[18672]["displayed_size"]
    print(dict(Counter(t["evidence"] for t in rows)))


if __name__ == "__main__":
    main()
