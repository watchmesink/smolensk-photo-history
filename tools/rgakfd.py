"""Preserve RGAKFD descriptions and keep proposed sites separate from mapped photos."""
import json
import re
from collections import defaultdict

from check import inside, link, need, read_csv, wording

BASE = "https://photo.rgakfd.ru/photo/"
FIELDS = ("archive_id inventory location date_text year_from year_to caption url status "
          "record_ids site_lat site_lon place evidence controls author_original author_url").split()


def checked(items, published, pastvu):
    """Match archive publications by full URL, including multi-panel catalog entries."""
    for r in items:
        k, url, status = r["archive_id"], r["url"], r["status"]
        need(k.startswith("R") and k[1:].isdigit() and url == BASE + k[1:], "Invalid archive link " + k)
        need(status in ("catalog", "pastvu", "review", "unplaced"), "Invalid archive decision " + k)
        for key in ("inventory", "location", "caption", "date_text"):
            if key != "date_text" or r[key]:
                wording(r[key])
        start, end = r["year_from"], r["year_to"]
        if start or end:
            need(bool(start and end) and 1826 <= int(start) <= int(end) <= 1979, "Check years " + k)
        name, credit = r["author_original"], r["author_url"]
        need(bool(name) == bool(credit), "Incomplete archive credit " + k)
        if name:
            wording(name)
            need(re.fullmatch(r"https://photo\.rgakfd\.ru/object/[1-9][0-9]*", credit),
                 "Invalid author authority URL " + k)
        ids = r["record_ids"].split()
        need(len(ids) == len(set(ids)) and bool(ids) == (status in ("catalog", "pastvu")),
             "Check catalog references " + k)
        need(set(published.get(url, ())) == (set(ids) if status == "catalog" else set()),
             "Archive publications changed for " + k)
        if status == "pastvu":
            need(len(ids) == 1 and ids[0] in pastvu, "Check PastVu match " + k)
        for key in ("site_lat", "site_lon", "place", "evidence", "controls"):
            need(bool(r[key]) == (status == "review"), "Check site fields " + k)
        if status == "review":
            need(inside(float(r["site_lon"]), float(r["site_lat"])), "Site outside the city " + k)
            wording(r["place"])
            wording(r["evidence"])
            for source in r["controls"].split():
                link(source)
        yield r


def install(db):
    published = defaultdict(set)
    for k, url in db.execute("SELECT record_id, url FROM atlas_publications WHERE url LIKE ?", (BASE + "%",)):
        published[url].add(k)
    pastvu = {k for k, in db.execute("SELECT id FROM atlas_records WHERE origin='pastvu'")}
    items = list(checked(read_csv("rgakfd-index.csv"), published, pastvu))
    db.executescript("""
        CREATE TABLE rgakfd_index(
            archive_id TEXT PRIMARY KEY, inventory TEXT NOT NULL, location TEXT NOT NULL,
            date_text TEXT, year_from INTEGER, year_to INTEGER, caption TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE, status TEXT NOT NULL, record_ids TEXT,
            site_lat REAL, site_lon REAL, place TEXT, evidence TEXT, controls TEXT,
            author_original TEXT, author_url TEXT);
        CREATE TABLE rgakfd_links(
            archive_id TEXT REFERENCES rgakfd_index(archive_id),
            record_id TEXT REFERENCES atlas_records(id),
            PRIMARY KEY(archive_id,record_id));
        CREATE VIEW rgakfd_mapped AS
            SELECT i.archive_id, i.inventory, i.date_text, i.caption, i.url AS archive_url,
                   l.record_id, r.group_id, r.lat, r.lon, r.pin_type, r.azimuth, r.url,
                   i.author_original, i.author_url
            FROM rgakfd_links l JOIN rgakfd_index i USING(archive_id)
            JOIN atlas_records r ON l.record_id = r.id WHERE r.group_id IS NOT NULL;
        CREATE VIEW rgakfd_review AS SELECT * FROM rgakfd_index WHERE status='review';
    """)
    db.executemany("INSERT INTO rgakfd_index VALUES (" + ",".join("?" for _ in FIELDS) + ")",
                   ([r[c] or None for c in FIELDS] for r in items))
    db.executemany("INSERT INTO rgakfd_links VALUES (?,?)",
                   ((r["archive_id"], k) for r in items for k in r["record_ids"].split()))


def write_review(db, path):
    features = []
    for row in db.execute("SELECT * FROM rgakfd_review ORDER BY archive_id"):
        properties = dict(zip(FIELDS, row))
        point = [properties.pop("site_lon"), properties.pop("site_lat")]
        features.append({"type": "Feature", "properties": properties,
                         "geometry": {"type": "Point", "coordinates": point}})
    obj = {"type": "FeatureCollection", "features": features}
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
