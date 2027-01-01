"""Build the combined Smolensk catalog from local, text-only sources."""
import csv
import json
import math
import sqlite3
import tempfile
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import documented
import rgakfd
from check import ROOT, check, inside, link, need, read_csv, wording
from pastvu_pairs import components, ends, read_pairs

SNAPSHOT = "2026-12-30"
PASTVU = "https://pastvu.com/p/"
ATTRIBUTION = ("PastVu contributors, https://pastvu.com/ · Smolensk Photo History, "
               "https://github.com/watchmesink/smolensk-photo-history · "
               "© OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright")
BEARINGS = dict(zip("N NE E SE S SW W NW".split(), range(0, 360, 45)))
COMPASS = "N NNE NE ENE E ESE SE SSE S SSW SW WSW W WNW NW NNW".split()
COLUMNS = ("id origin title year_from year_to lat lon azimuth direction pin_type "
           "location_class radius_band_m url source locator").split()
GROUP = COLUMNS + ["member_ids", "flags"]
RECORD = COLUMNS + ["group_id", "status", "place", "evidence", "controls"]
MAPPED = {"additional", "documented", "mapped", "placed"}


def pastvu_records(raw):
    """Keep unknown directions and unmapped cards explicit. Never infer a city-center pin."""
    for r in raw:
        cid, url, code = r["cid"], r["url"], r["direction"]
        need(str(int(cid)) == cid and int(cid) > 0 and url == PASTVU + cid, "Check PastVu ID " + cid)
        wording(r["title"])
        wording(r["district"])
        need(code in BEARINGS or code in ("", "AERO"), "Check direction on P" + cid)
        start, end = int(r["year_from"]), int(r["year_to"])
        need(1826 <= start <= 1979 and start <= end, "Check years on P" + cid)
        need(bool(r["lat"]) == bool(r["lon"]), "Incomplete coordinates on P" + cid)
        lat, lon = (float(r[k]) if r[k] else None for k in ("lat", "lon"))
        if lat is not None:
            need(inside(lon, lat), "Outside the city on P" + cid)
        status = "crosses_1979" if end > 1979 else "unplaced" if lat is None else "mapped"
        yield dict(id="P" + cid, title=r["title"], year_from=start, year_to=end,
                   dating="PastVu date range", url=url, locator="P" + cid, place=r["district"],
                   lat=lat, lon=lon, azimuth=BEARINGS.get(code), location_class=None,
                   pin_type="pastvu" if lat is not None else None, radius_m=None,
                   radius_band_m=None, interior=None, aerial=True if code == "AERO" else None,
                   evidence="PastVu record " + cid, controls=[], comparison="PastVu",
                   issue=None, owner=None, direction=code or None, origin="pastvu",
                   source="PastVu", status=status)


def placed_cards(cards, placements):
    """Add an independent pin only where the original gallery has none."""
    remaining = {}
    for r in placements:
        key = "P" + r["cid"]
        need(key not in remaining, "Repeated placement " + key)
        remaining[key] = r
    for p in cards:
        key = p["id"]
        r = remaining.pop(key, None)
        if r is None:
            yield p
            continue
        need(p["status"] == "unplaced" and p["lat"] is None, "PastVu already places " + key)
        for k in ("place", "evidence", "controls"):
            wording(r[k])
        controls = r["controls"].split()
        for url in controls:
            link(url)
        need(any(url != p["url"] for url in controls), "Missing independent control " + key)
        lat, lon = float(r["lat"]), float(r["lon"])
        need(math.isfinite(lat) and math.isfinite(lon) and inside(lon, lat), "Invalid placement " + key)
        grade = r["location_class"]
        radius = int(r["radius_band_m"]) if r["radius_band_m"] else None
        angle = int(r["azimuth"]) if r["azimuth"] else None
        need(grade in {"A", "B", "C"}, "Check location class " + key)
        need(r["interior"] in {"true", "false", ""}, "Check interior " + key)
        if grade == "C":
            need(radius is None and angle is None, "A scene has no radius or bearing " + key)
        else:
            need(radius and radius > 0, "Missing camera radius " + key)
            need(angle is None or 0 <= angle < 360, "Check bearing " + key)
        direction = COMPASS[int(angle / 22.5 + 0.5) % 16] if angle is not None else None
        yield dict(p, status="placed", lat=lat, lon=lon, place=r["place"], location_class=grade,
                   pin_type="scene" if grade == "C" else "camera", radius_m=radius,
                   radius_band_m=radius, azimuth=angle, direction=direction, controls=controls,
                   evidence=r["evidence"], interior={"true": True, "false": False}.get(r["interior"]))
    need(not remaining, "Unknown PastVu cards " + str(sorted(remaining)))


def join_records(additions, pastvu, pairs):
    """Keep every original pin searchable. Assign a key only to eligible records."""
    records = list(additions) + list(pastvu)
    by_id = {p["id"]: p for p in records}
    need(len(by_id) == len(records), "Duplicate atlas ID")
    for p in records:
        p["group_id"] = p["id"] if p["status"] in MAPPED else None
    for row in pairs:
        a, b = ("P" + str(k) for k in ends(row))
        need(a in by_id and b in by_id, f"Missing card in reviewed pair {a} / {b}")
        mapped = all(by_id[k]["status"] == "mapped" for k in (a, b))
        need(mapped == (row["scope"] == "mapped"), f"Check pair scope {a} / {b}")
    eligible = [dict(r, scope="mapped") for r in pairs
                if all(by_id["P" + str(k)]["group_id"] for k in ends(r))]
    for members in components(eligible):
        for cid in members:
            by_id["P" + str(cid)]["group_id"] = "P" + str(min(members))
    for row in eligible:
        if row["relation"] in ("separate", "composite"):
            a, b = ("P" + str(k) for k in ends(row))
            need(by_id[a]["group_id"] != by_id[b]["group_id"], f"Conflicting merge {a} / {b}")
    return records


def collect(additions, seed):
    titles = {r["id"]: r["source"] for r in seed}
    prepared = []
    for p in additions:
        name = titles.get(p["id"], "Contributor report #" + str(p["issue"]))
        prepared.append(dict(p, origin="additional", source=name, status="additional"))
    raw = read_csv("pastvu.csv")
    known = {"P" + r["cid"]: r["url"] for r in raw}
    prepared.extend(documented.entries(read_csv("documented.csv"), known, prepared))
    prepared.extend(documented.archive_entries(read_csv("archival-scenes.csv"), known, prepared))
    for p in prepared:
        d = p["azimuth"]
        p["direction"] = COMPASS[int(d / 22.5 + 0.5) % 16] if d is not None else None
    cards = placed_cards(pastvu_records(raw), read_csv("pastvu-placements.csv"))
    return join_records(prepared, cards, read_pairs())


def reviews():
    notes = {}
    report = ROOT / "base/methods/pastvu/README.md"
    headings = {s[3:].lower().replace(" ", "-") for s in report.read_text(encoding="utf-8").splitlines()
                if s.startswith("## ")}
    for row in read_csv("methods/pastvu/review.csv"):
        key, axis = row["group_id"], row["axis"]
        need((key, axis) not in notes, "Repeated review for " + key)
        need(axis in {"dates", "pins", "bearings"}, "Invalid review axis for " + key)
        need(row["assessment"] in {"favored", "tentative", "open"}, "Invalid assessment for " + key)
        need(bool(row["preferred_id"]) == (row["assessment"] != "open"), "Check preference for " + key)
        need(row["section"] in headings, "Missing section for " + key)
        wording(row["summary"])
        notes[key, axis] = row
    return notes


def preference(notes, key, flags, rows):
    """Choose one source for display. A heading alone never moves the point."""
    ids = {p["id"] for p in rows}
    display, bearing = None, None
    for axis in ("pins", "dates", "bearings"):
        item = notes.pop((key, axis), None)
        if not item:
            continue
        need(axis in flags, "Stale review for " + key + " " + axis)
        choice = item["preferred_id"]
        need(not choice or choice in ids, "Unrelated preferred card for " + key)
        if axis == "bearings":
            if item["assessment"] == "favored":
                bearing = choice
        elif not display:
            display = choice
    return display or key, bearing


def grouped(records):
    """Preserve the stable group key and every source date even after review."""
    notes = reviews()
    groups = defaultdict(list)
    for p in records:
        if p["group_id"]:
            groups[p["group_id"]].append(p)
    for key in sorted(groups):
        rows = groups[key]
        flags = []
        if max(p["year_from"] for p in rows) > min(p["year_to"] for p in rows):
            flags.append("dates")
        if any(math.hypot((a["lat"] - b["lat"]) * 111320, (a["lon"] - b["lon"]) * 64328) > 100
               for a, b in combinations(rows, 2)):
            flags.append("pins")
        if len({p["direction"] for p in rows if p["direction"]}) > 1:
            flags.append("bearings")
        display, bearing = preference(notes, key, flags, rows)
        first = next(p for p in rows if p["id"] == display)
        # A removal label may identify the surviving card. Follow it only inside a verified group.
        if len(rows) > 1 and first["title"].casefold().startswith("дубль "):
            parts = first["title"].split()
            first = next((p for p in rows if "/p/" + p["id"][1:] in parts), first)
        g = {k: first[k] for k in COLUMNS}
        g["id"] = key
        g["member_ids"] = " ".join(sorted(p["id"] for p in rows))
        g["year_from"] = min(p["year_from"] for p in rows)
        g["year_to"] = max(p["year_to"] for p in rows)
        if "pins" in flags or ("bearings" in flags and not bearing):
            g["azimuth"] = g["direction"] = None
        elif bearing:
            card = next(p for p in rows if p["id"] == bearing)
            need(card["azimuth"] is not None, "Missing reviewed bearing for " + key)
            g["azimuth"], g["direction"] = card["azimuth"], card["direction"]
        g["flags"] = " ".join(flags)
        yield g
    need(not notes, "Missing groups for reviews " + str(sorted(notes)))


def publications(records, seed_links):
    """Return all links including different panels of the same publication."""
    linked = defaultdict(list)
    for r in seed_links:
        linked[r["photo_id"]].append(r)
    for p in records:
        if p["id"] in linked:
            for r in linked[p["id"]]:
                yield (p["id"], r["publication_id"], r["source"], r["locator"], r["url"])
        else:
            yield (p["id"], p["id"], p["source"], p["locator"], p["url"])


def ordered(rows, fields):
    for row in rows:
        yield [(" ".join(row[k]) if k == "controls" else row[k]) for k in fields]


def write_csv(path, rows, fields=GROUP):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(fields)
        for row in ordered(rows, fields):
            out.writerow(["'" + s if isinstance(s, str) and s.lstrip().startswith(("=", "+", "-", "@"))
                          else s for s in row])


def write_map(path, groups):
    features = []
    for g in groups:
        props = {k: v for k, v in g.items() if k not in ("lat", "lon")}
        features.append(dict(type="Feature", id=g["id"], properties=props,
                             geometry=dict(type="Point", coordinates=[g["lon"], g["lat"]])))
    data = dict(type="FeatureCollection", attribution=ATTRIBUTION,
                pastvu_snapshot=SNAPSHOT, features=features)
    path.write_text(json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n",
                    encoding="utf-8")


def install(db, records, groups, links):
    """Populate either a fresh SQLite file or the local research database."""
    common = """
        id TEXT PRIMARY KEY NOT NULL, origin TEXT NOT NULL CHECK(origin IN ('pastvu','additional','documented')),
        title TEXT NOT NULL, year_from INTEGER NOT NULL, year_to INTEGER NOT NULL,
        lat REAL, lon REAL, azimuth INTEGER CHECK(azimuth BETWEEN 0 AND 359),
        direction TEXT, pin_type TEXT, location_class TEXT, radius_band_m INTEGER,
        url TEXT NOT NULL, source TEXT NOT NULL, locator TEXT NOT NULL"""
    db.executescript(f"""
        PRAGMA foreign_keys=ON;
        CREATE TABLE atlas({common}, member_ids TEXT NOT NULL, flags TEXT NOT NULL,
            CHECK(year_from<=year_to AND year_to<=1979 AND lat IS NOT NULL AND lon IS NOT NULL));
        CREATE TABLE atlas_records({common},
            group_id TEXT REFERENCES atlas(id), status TEXT NOT NULL, place TEXT NOT NULL,
            evidence TEXT NOT NULL, controls TEXT NOT NULL,
            CHECK(status IN ('mapped','additional','documented','placed','unplaced','crosses_1979')),
            CHECK((group_id IS NULL)=(status IN ('unplaced','crosses_1979'))),
            CHECK((lat IS NULL)=(lon IS NULL)),
            CHECK(group_id IS NULL OR (year_to<=1979 AND lat IS NOT NULL)));
        CREATE TABLE atlas_pastvu(
            cid INTEGER PRIMARY KEY, title TEXT NOT NULL, year_from INTEGER NOT NULL,
            year_to INTEGER NOT NULL, lat REAL, lon REAL, direction TEXT, district TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE);
        CREATE TABLE atlas_publications(
            record_id TEXT NOT NULL REFERENCES atlas_records(id), publication_id TEXT NOT NULL,
            source TEXT NOT NULL, locator TEXT NOT NULL, url TEXT NOT NULL,
            PRIMARY KEY(record_id,publication_id));
        CREATE TABLE atlas_notes(
            group_id TEXT NOT NULL REFERENCES atlas(id), axis TEXT NOT NULL,
            assessment TEXT NOT NULL, preferred_id TEXT REFERENCES atlas_records(id),
            summary TEXT NOT NULL, section TEXT NOT NULL, PRIMARY KEY(group_id,axis));
        CREATE TABLE atlas_info(key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE VIEW atlas_placements AS SELECT * FROM atlas_records WHERE status='placed';
        CREATE VIEW atlas_documented AS SELECT * FROM atlas_records WHERE status='documented';
        CREATE VIEW atlas_review AS SELECT * FROM atlas_records WHERE group_id IS NULL;
        CREATE VIEW atlas_mapped AS SELECT * FROM atlas_records WHERE group_id IS NOT NULL;
        CREATE VIEW atlas_conflicts AS SELECT * FROM atlas WHERE flags!='';
        CREATE INDEX atlas_by_date ON atlas(year_from,year_to);
        CREATE INDEX atlas_by_point ON atlas(lat,lon);
        CREATE INDEX atlas_by_group ON atlas_records(group_id);
        CREATE INDEX atlas_by_link ON atlas_publications(url);
    """)
    db.executemany("INSERT INTO atlas_info VALUES (?,?)",
                   [("attribution", ATTRIBUTION), ("pastvu_snapshot", SNAPSHOT),
                    ("documented", "Museum and archive descriptions only. Count separately until the prints are compared."),
                    ("bearing", "Clockwise from north. PastVu compass sectors use their centers."),
                    ("groups", "Stable group key. PastVu locator gives the display card. See atlas_notes for conflicts.")])
    for name, rows, fields in [("atlas", groups, GROUP), ("atlas_records", records, RECORD)]:
        db.executemany(f"INSERT INTO {name} VALUES (" + ",".join("?" for _ in fields) + ")",
                       ordered(rows, fields))
    db.executemany("INSERT INTO atlas_pastvu VALUES (?,?,?,?,?,?,?,?,?)",
                   ((r["cid"], r["title"], r["year_from"], r["year_to"], r["lat"] or None,
                     r["lon"] or None, r["direction"] or None, r["district"], r["url"])
                    for r in read_csv("pastvu.csv")))
    db.executemany("INSERT INTO atlas_publications VALUES (?,?,?,?,?)", links)
    db.executemany("INSERT INTO atlas_notes VALUES (?,?,?,?,?,?)",
                   ((k, axis, r["assessment"], r["preferred_id"] or None, r["summary"], r["section"])
                    for (k, axis), r in reviews().items()))
    rgakfd.install(db)
    need(not db.execute("PRAGMA foreign_key_check").fetchall(), "Broken atlas reference")
    missing = db.execute("""SELECT id FROM atlas_records LEFT JOIN atlas_publications
                          ON id=record_id WHERE record_id IS NULL LIMIT 1""").fetchone()
    need(not missing, "Missing publication for " + str(missing))
    db.commit()


def describe(records, groups):
    counts = Counter(p["status"] for p in records)
    print(f"{len(groups):,} map groups · {sum(counts[k] for k in MAPPED):,} mapped records · "
          f"{counts['additional']:,} additional photographs · {counts['documented']} museum and archive descriptions · "
          f"{counts['placed']} new PastVu placements")
    print(f"Review separately · {counts['unplaced']} unplaced · {counts['crosses_1979']} crossing 1979")


def main():
    from catalog import inventory

    seed, reports = check()
    records = collect(inventory(seed, reports), seed)
    groups = list(grouped(records))
    target = ROOT / "dist"
    target.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target) as temp:
        folder = Path(temp)
        write_csv(folder / "atlas.csv", groups)
        write_map(folder / "atlas.geojson", groups)
        write_csv(folder / "records.csv", records, RECORD)
        db = sqlite3.connect(folder / "smolensk.sqlite")
        try:
            install(db, records, groups, publications(records, read_csv("publications.csv")))
            rgakfd.write_review(db, folder / "rgakfd-review.geojson")
            need(db.execute("PRAGMA integrity_check").fetchone() == ("ok",), "SQLite integrity check failed")
        finally:
            db.close()
        for f in folder.iterdir():
            f.replace(target / f.name)
    describe(records, groups)
    print("dist/atlas.csv · dist/atlas.geojson · dist/records.csv · dist/smolensk.sqlite")


if __name__ == "__main__":
    main()
