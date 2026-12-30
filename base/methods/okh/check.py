"""Check the viewer register offline. Optional arguments are paths to
the RU and DE HTML records for 558 followed by the RU and DE records for 560.
"""
import csv
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


def metadata(path):
    text = Path(path).read_text(encoding="utf-8")
    match = re.search(r"^\s*pages:\s*(\[.*?\]),\s*$", text, re.MULTILINE)
    assert match, "Missing page metadata in " + path
    return [(v["id"], v["w"], v["h"]) for v in json.loads(match[1])]


def main(args):
    if len(args) not in (0, 4):
        raise SystemExit("Supply either zero paths or RU558 DE558 RU560 DE560")
    with Path(__file__).with_name("pages.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len(set(t["page_id"] for t in rows)) == 175
    for i, (file, node_id, leaves, count, first, last) in enumerate(
        [(558, 1356, 104, 158, 65147, 65372), (560, 1358, 8, 17, 65923, 65968)]
    ):
        key = f"ЦАМО РФ ф. 500 оп. 12451 д. {file}"
        positions = [t for t in rows if t["file"] == key]
        assert len(positions) == count
        labels = []
        for j, t in enumerate(positions, 1):
            assert (int(t["leaves"]), int(t["viewer_page"])) == (leaves, j)
            u = urlsplit(t["viewer_url"])
            assert u.scheme == "https" and u.netloc == "wwii.germandocsinrussia.org"
            assert u.path.split("-")[0] == f"/ru/nodes/{node_id}"
            assert u.fragment == f"page/{j}/mode/inspect/zoom/4" and not u.query
            labels.append(
                tuple(int(t[k]) for k in ("page_id", "width_px", "height_px"))
            )
        assert all(min(t) > 0 for t in labels)
        assert labels[0][0] == first and labels[-1][0] == last
        if args:
            assert labels == metadata(args[2 * i]) == metadata(args[2 * i + 1])
        print(f"{file} · {leaves} leaves · {len(labels)} viewer pages")


if __name__ == "__main__":
    main(sys.argv[1:])
