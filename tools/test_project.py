"""Run with python3 tools/test_project.py. No API and no image files."""
import csv
import json
import runpy
import sqlite3
import tempfile

import atlas
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path

from check import link, ROOT, check, unique, validate, read_csv, inside
from pastvu_pairs import BASELINE, components, discrepancy, ends, read_pairs
from catalog import museum_review, reference_rows, museum_items, inventory, search, export, streets, album_topics, select, period_of


def example(name):
    return json.loads((ROOT / "examples" / (name + ".json")).read_text("utf-8"))


class TestAtlas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.seed, _ = check()
        cls.rows = atlas.collect(inventory(cls.seed, []), cls.seed)
        cls.by_id = {p["id"]: p for p in cls.rows}
        cls.groups = list(atlas.grouped(cls.rows))
        cls.by_group = {g["id"]: g for g in cls.groups}

    def test_gallery_and_scope(self):
        raw = read_csv("pastvu.csv")
        self.assertEqual(len(raw), 5238)
        self.assertEqual(set(raw[0]), set("cid title year_from year_to lat lon direction district url".split()))
        self.assertEqual(len(self.by_id), len(self.seed) + len(raw) + len(read_csv("documented.csv")) + len(read_csv("archival-scenes.csv")))
        statuses = Counter(p["status"] for p in self.rows)
        self.assertEqual(statuses["additional"], len(self.seed))
        self.assertEqual(statuses["mapped"], BASELINE)
        self.assertEqual(statuses["crosses_1979"], 53)
        self.assertEqual(statuses["unplaced"] + statuses["placed"], 78)
        for r in raw:
            p = self.by_id["P" + r["cid"]]
            self.assertEqual(p["url"], "https://pastvu.com/p/" + r["cid"])
            self.assertEqual(bool(p["group_id"]), p["lat"] is not None and p["year_to"] <= 1979)
            if p["status"] == "mapped":
                self.assertEqual(p["pin_type"], "pastvu")
                self.assertIsNone(p["location_class"])
                self.assertIsNone(p["radius_band_m"])
                self.assertEqual(p["azimuth"], atlas.BEARINGS.get(r["direction"]))
        summary = Counter(period_of(p) for p in self.rows if p["status"] == "mapped")
        self.assertEqual(summary, {"prewar": 1537, "wartime": 1577, "postwar": 1969, "mixed": 24})

    def test_pastvu_card_numbers(self):
        rows = [self.by_id[k] for k in ("P231104", "P2311048", "P2311049")]
        for query in ("P231104", "https://pastvu.com/p/231104"):
            with self.subTest(query=query):
                self.assertEqual([p["id"] for _, p in search(rows, query)], ["P231104"])
        # A complete link in the comparison controls must still be searchable.
        self.assertIn("E41a", {p["id"] for _, p in search(self.rows, "https://pastvu.com/p/558083")})

    def test_documented_offsets(self):
        rows = read_csv("documented.csv")
        shifted = [r for r in rows if r["offset_east_m"]]
        self.assertTrue(shifted)
        sites = {r["catalog_id"]: r for r in read_csv("museum-index.csv")}
        for r in shifted:
            p = self.by_id["GK" + r["catalog_id"]]
            site = sites[r["catalog_id"]]
            self.assertEqual(p["pin_type"], "camera")
            self.assertIsNotNone(p["azimuth"])
            self.assertAlmostEqual((p["lon"] - float(site["lon"])) * 64327.92596,
                                   int(r["offset_east_m"]), delta=0.1)
            self.assertAlmostEqual((p["lat"] - float(site["lat"])) * 111319.6577,
                                   int(r["offset_north_m"]), delta=0.1)
        known = {"P" + r["cid"]: r["url"] for r in read_csv("pastvu.csv")}
        for change in ({"offset_east_m": ""}, {"offset_north_m": ""},
                       {"offset_east_m": "500000"}, {"radius_m": ""}, {"azimuth": ""},
                       {"location_class": "C", "radius_m": "", "azimuth": ""}):
            with self.assertRaises(ValueError):
                list(atlas.documented.entries([dict(shifted[0], **change)], known, []))

    def test_archival_scenes(self):
        rows = read_csv("archival-scenes.csv")
        keys = {p["id"] for p in rows}
        self.assertEqual(len(keys), len(rows))
        self.assertEqual(keys, {p["id"] for p in self.rows if p["origin"] == "documented"
                                and not p["id"].startswith("GK")})
        for row in rows:
            key = row["id"]
            self.assertEqual(self.by_group[key]["origin"], "documented")
            p = self.by_id[key]
            self.assertEqual(p["location_class"], row["location_class"])
            self.assertEqual(p["locator"], row["locator"])
            if row["location_class"] == "C":
                self.assertEqual((p["pin_type"], p["azimuth"], p["radius_band_m"]), ("scene", None, None))
            else:
                self.assertEqual((p["pin_type"], p["radius_band_m"]), ("camera", int(row["radius_m"])))
                self.assertEqual(p["azimuth"], int(row["azimuth"]) if row["azimuth"] else None)
            self.assertIn("metadata only", self.by_id[key]["source"])
        known = {"P" + p["cid"]: p["url"] for p in read_csv("pastvu.csv")}
        for change in (dict(id="P1"), dict(url="file:///tmp/a"), dict(year_to="1980"), dict(lat="50"),
                       dict(checked_pastvu="P0"), dict(view="film"), dict(issue="0"),
                       dict(location_sources=rows[0]["url"]), dict(locator=""),
                       dict(location_class="C", azimuth="10"), dict(location_class="C", radius_m="10"),
                       dict(location_class="B", radius_m=""), dict(location_class="A", radius_m="-1"),
                       dict(location_class="B", radius_m="50", azimuth="360")):
            with self.assertRaises(ValueError):
                list(atlas.documented.archive_entries([dict(rows[0], **change)], known, []))
        with self.assertRaises(ValueError):
            list(atlas.documented.archive_entries([rows[0], rows[0]], known, []))
        with self.assertRaises(ValueError):
            dup = dict(rows[0], id="ARC-ANOTHER-ITEM")
            list(atlas.documented.archive_entries([rows[0], dup], known, []))

    def test_documented_records(self):
        rows = read_csv("documented.csv")
        keys = {"GK" + r["catalog_id"] for r in rows}
        self.assertEqual(keys, {p["id"] for p in self.rows if p["origin"] == "documented"
                                and p["id"].startswith("GK")})
        self.assertEqual(len(keys), len(rows))
        for key in keys:
            p = self.by_id[key]
            self.assertEqual(p["group_id"], key)
            self.assertIn("metadata only", p["source"])
            self.assertEqual(self.by_group[key]["origin"], "documented")
            self.assertTrue(p["controls"])
            self.assertTrue(inside(p["lon"], p["lat"]))
            if p["pin_type"] == "scene":
                self.assertIsNone(p["azimuth"])
                self.assertIsNone(p["radius_band_m"])
        known = {"P" + r["cid"]: r["url"] for r in read_csv("pastvu.csv")}
        for bad in [dict(rows[0], year_to="1980"), dict(rows[0], checked_pastvu="P0"),
                    dict(rows[0], location_class="C", azimuth="10"), dict(rows[0], catalog_id="0"),
                    dict(rows[0], catalog_id="9071294")]:
            with self.assertRaises(ValueError):
                list(atlas.documented.entries([bad], known, []))
        with self.assertRaises(ValueError):
            list(atlas.documented.entries([rows[0], rows[0]], known, []))
        with self.assertRaises(ValueError):
            list(atlas.documented.entries(rows[:1], known, self.rows))

    def test_new_pastvu_locations(self):
        rows = read_csv("pastvu-placements.csv")
        self.assertEqual(len(rows), sum(p["status"] == "placed" for p in self.rows))
        for r in rows:
            p = self.by_id["P" + r["cid"]]
            self.assertEqual((p["origin"], p["status"]), ("pastvu", "placed"))
            self.assertTrue(p["controls"])
            self.assertIn(p["group_id"], self.by_group)
            if p["location_class"] == "C":
                self.assertEqual((p["pin_type"], p["azimuth"], p["direction"], p["radius_m"]),
                                 ("scene", None, None, None))
        raw = {p["id"]: p for p in atlas.pastvu_records(read_csv("pastvu.csv"))}
        a = next(r for r in rows if r["cid"] == "167594")
        src = raw["P167594"]
        self.assertEqual(src["status"], "unplaced")
        self.assertIsNone(src["lat"])
        self.assertEqual(self.by_id["P167595"]["lat"], self.by_id["R1319812"]["lat"])
        self.assertEqual(self.by_id["P2001833"]["lon"], self.by_id["R48922"]["lon"])
        self.assertIsNone(next(atlas.placed_cards([dict(src, azimuth=315, direction="NW")], [a]))["direction"])
        cam = dict(a, location_class="B", radius_band_m="600", azimuth="0")
        p, = atlas.placed_cards([src], [cam])
        self.assertEqual((p["direction"], p["azimuth"], p["radius_m"]), ("N", 0, 600))
        for bad in [dict(cid="42"), dict(lat="nan"), dict(lon="0"), dict(controls=""),
                    dict(controls=src["url"]), dict(controls="file://bad"), dict(azimuth="0"),
                    dict(radius_band_m="5"), dict(interior="wrong"), dict(location_class="B")]:
            with self.assertRaises(ValueError):
                list(atlas.placed_cards([src], [dict(a, **bad)]))
        with self.assertRaises(ValueError):
            list(atlas.placed_cards([src], [a, a]))
        with self.assertRaises(ValueError):
            list(atlas.placed_cards([raw["P162092"]], [dict(a, cid="162092")]))

    def test_imperial_visit(self):
        rows = read_csv("methods/imperial-visit/archive.csv")
        self.assertEqual(len(rows), 18)
        self.assertEqual(len({r["inventory"] for r in rows}), 18)
        self.assertEqual(sum(bool(r["pastvu"]) for r in rows), 4)
        links = {r["url"]: r["photo_id"] for r in read_csv("publications.csv")}
        for r in rows:
            link(r["archive_url"])
            self.assertNotEqual(bool(r["catalog_id"]), bool(r["pastvu"]))
            if r["catalog_id"]:
                self.assertEqual(links[r["archive_url"]], r["catalog_id"])
            else:
                self.assertEqual(self.by_id[r["pastvu"]]["origin"], "pastvu")
        self.assertEqual(self.by_id["O976102119448"]["year_to"], 1914)
        self.assertEqual(self.by_id["O976102119448"]["year_from"], 1912)

    def test_album_sequence(self):
        rows = read_csv("methods/imperial-visit/albums.csv")
        self.assertEqual(len(rows), len({r["item_url"] for r in rows}))
        self.assertEqual(sum(r["studied_item_page"] == "true" for r in rows), 15)
        self.assertEqual([r["online_title"] for r in rows],
                         [f"{i:04d}" for i in range(304, 325)] + [str(i) for i in range(256, 274)])
        self.assertEqual([r["pastvu_id"] for r in rows if r["pastvu_id"]],
                         ["P2065032", "P2065030", "P2065029", "P2065028", "P2065031"])
        for r in rows:
            link(r["item_url"])
            self.assertEqual(r["date_taken_unknown"], "true")
            if r["pastvu_id"]:
                self.assertEqual(self.by_id[r["pastvu_id"]]["year_from"], 1912)
            if r["online_title"] in ("0314", "0315"):
                self.assertFalse(r["pastvu_id"])
                self.assertEqual(r["studied_item_page"], "true")

    def test_market_review(self):
        rows = read_csv("methods/market/may-1943.csv")
        self.assertEqual(len(rows), len({r["inventory"] for r in rows}))
        self.assertEqual(len({r["url"] for r in rows}), 24)
        placed = {r["catalog_id"]: r for r in rows if r["catalog_id"]}
        self.assertEqual(set(placed), {"R1201316", "R1209780", "R1209956"})
        for key, row in placed.items():
            p = self.by_id[key]
            self.assertEqual((p["url"], p["pin_type"], p["azimuth"]), (row["url"], "scene", None))
            self.assertIn(row["inventory"], p["locator"])

    def test_nac_series(self):
        rows = read_csv("methods/nac/index.csv")
        index = {int(r["accession"].split("-")[1]): r for r in rows}
        self.assertEqual(len(index), len(rows))
        self.assertEqual(set(range(1883, 1897)), set(range(1883, 1897)) & set(index))
        self.assertEqual(index[1892]["result"], "review_site")
        self.assertEqual(index[1894]["result"], "regional")
        self.assertEqual(index[1896]["image_match"], "P287922 P921782")
        for r in rows:
            link(r["source_record"])
            if r["audiovis"]:
                link(r["audiovis"])
            for p in (r["image_match"] + " " + r["direct_citation"]).split():
                self.assertIn(p, self.by_id)
        self.assertEqual(self.by_id["O875582572056"]["pin_type"], "scene")
        self.assertIsNone(self.by_id["O875582572056"]["azimuth"])

    def test_postal_sidings(self):
        for key in ["HV5_4", "HV5_5", "HV6_3", "HV6_4"]:
            row = self.by_id[key]
            self.assertEqual(row["pin_type"], "camera")
            self.assertIsNotNone(row["azimuth"])
            self.assertGreaterEqual(int(row["radius_band_m"]), 100)
        for key in ["HV5_6", "HV6_1", "HV6_2"]:
            row = self.by_id[key]
            self.assertEqual(row["pin_type"], "scene")
            self.assertIsNone(row["azimuth"])

    def test_hospital_train(self):
        rows = read_csv("methods/station/fortepan.csv")
        self.assertEqual(len({r["fortepan_id"] for r in rows}), 30)
        hits = [r for r in rows if r["search_result"] == "true"]
        self.assertEqual(len(hits), 15)
        self.assertEqual(Counter(r["verdict"] for r in hits),
                         Counter(catalog=1, pastvu=6, outside=8))
        for r in rows:
            self.assertEqual(r["url"], "https://fortepan.hu/hu/photos/?id=" + r["fortepan_id"])
            if r["record_id"]:
                self.assertEqual(r["city_original"], "Szmolenszk")
                self.assertIn(r["record_id"], self.by_id)
            if r["verdict"] == "pastvu":
                self.assertLessEqual(int(r["matched_features"]), int(r["tested_features"]))
        for key in ["A0294", "A0777"]:
            self.assertEqual(self.by_id[key]["pin_type"], "camera")
        self.assertNotEqual(self.by_id["A0294"]["group_id"], self.by_id["A0777"]["group_id"])

    def test_liberation_credits(self):
        rows = read_csv("methods/liberation/credits.csv")
        index = {r["catalog_id"]: r for r in read_csv("museum-index.csv")}
        self.assertEqual(len({r["catalog_id"] for r in rows}), 71)
        self.assertEqual(len(rows), 71)
        self.assertEqual(Counter(r["author_role"] for r in rows),
                         Counter(subject=42, credit=10, blank=19))
        self.assertEqual(sum(r["acquisition"] == "purchase" for r in rows), 18)
        for r in rows:
            ref = index.get(r["catalog_id"])
            self.assertEqual(bool(ref), r["in_index"] == "true")
            self.assertEqual(bool(r["authors_original"]), r["author_role"] != "blank")
            self.assertEqual(bool(r["obtaining_source_original"]), r["acquisition"] != "blank")
            link(r["url"])
            if ref:
                self.assertEqual(ref["author_original"], r["authors_original"])
                self.assertEqual(ref["inventory"], r["inventory"])
                self.assertEqual(ref["url"], r["url"])

    def test_rgakfd(self):
        rows = read_csv("rgakfd-index.csv")
        index = {r["archive_id"]: r for r in rows}
        self.assertEqual(len(index), len(rows))
        self.assertGreaterEqual(len(index), 293)
        self.assertEqual(index["R256822"]["date_text"], "октябрь 12943")
        self.assertFalse(index["R256822"]["year_from"])
        self.assertEqual(index["R1199506"]["date_text"], "05.943")
        self.assertEqual(index["R476844727"]["inventory"], "Альбом 46, № 4")
        self.assertEqual(index["R267398"]["record_ids"], "UFR267398a UFR267398b")
        self.assertEqual(index["R1197572"]["record_ids"], "P837426")
        self.assertEqual(index["R255930"]["author_original"], "Кислов Фёдор Иванович")
        self.assertEqual(index["R670804"]["author_original"], "Кислов")
        self.assertEqual(index["R670804"]["author_url"], "https://photo.rgakfd.ru/object/37438")
        self.assertNotEqual(index["R255930"]["author_url"], index["R670804"]["author_url"])
        self.assertFalse(index["R264546"]["author_original"])
        self.assertFalse(index["R264546"]["author_url"])
        self.assertEqual(sum(bool(r["author_original"]) for r in rows), 90)
        row = index["R267398"]
        pubs = {row["url"]: set(row["record_ids"].split())}
        for change in ({"record_ids": "UFR267398a"}, {"status": "unplaced"},
                       {"year_to": "1980"}, {"site_lat": "54.79"}, {"url": "https://example.com"},
                       {"author_original": "Example", "author_url": ""},
                       {"author_original": "", "author_url": "https://photo.rgakfd.ru/object/1"},
                       {"author_original": "Example", "author_url": "https://photo.rgakfd.ru/photo/1"}):
            with self.assertRaises(ValueError):
                list(atlas.rgakfd.checked([dict(row, **change)], pubs, set()))

    def test_no_invented_coordinates_or_bearings(self):
        raw = read_csv("pastvu.csv")
        unplaced = next(x for x in raw if x["cid"] == "1653583")
        p, = atlas.pastvu_records([unplaced])
        self.assertIsNone(p["lat"])
        self.assertEqual(p["azimuth"], 0)
        self.assertEqual(search([p], near=(54.79, 32.05, 99999)), [])
        self.assertIsNone(self.by_id["P2584869"]["azimuth"])
        self.assertIsNone(self.by_id["P2584869"]["radius_band_m"])
        self.assertEqual(list(select([self.by_id["P162092"]], view="ground")), [])
        for bad in [dict(lon="32.05"), dict(url="https://pastvu.com/p/42"), dict(direction="NA"),
                    dict(year_to="1800"), dict(title="=123"), dict(lat="nan", lon="32.1")]:
            with self.assertRaises(ValueError):
                list(atlas.pastvu_records([dict(unplaced, **bad)]))

    def test_notes_and_display_choices(self):
        notes = atlas.reviews()
        self.assertEqual(set(notes), {(k, flag) for k, g in self.by_group.items()
                                     for flag in g["flags"].split()})
        for (k, axis), note in notes.items():
            group = self.by_group[k]
            if note["preferred_id"]:
                self.assertIn(note["preferred_id"], group["member_ids"].split())
            self.assertEqual(group["url"], self.by_id[group["locator"]]["url"])
            if "pins" in group["flags"]:
                self.assertIsNone(group["azimuth"])
            if axis == "bearings" and note["assessment"] != "favored":
                self.assertIsNone(group["azimuth"])
        hill = self.by_group["P232648"]
        self.assertEqual(hill["locator"], "P343001")
        self.assertEqual(hill["lat"], self.by_id["P343001"]["lat"])
        self.assertNotEqual(hill["lat"], self.by_id["P232648"]["lat"])
        may = self.by_group["P1161744"]
        self.assertEqual((may["locator"], may["year_from"], may["year_to"]), ("P2311165", 1921, 1925))
        self.assertEqual(self.by_group["P1575571"]["azimuth"], 90)
        self.assertIsNone(self.by_group["P460730"]["azimuth"])
        bad = {("P232648", "pins"): {"preferred_id": "P759038"}}
        with self.assertRaises(ValueError):
            atlas.preference(bad, "P232648", ["pins"], [self.by_id["P232648"]])

    def test_groups_and_disagreements(self):
        flagged = self.by_group["P759038"]
        self.assertEqual(set(flagged["member_ids"].split()), {"P759038", "P2657654"})
        self.assertEqual(set(flagged["flags"].split()), {"pins", "bearings"})
        self.assertIsNone(flagged["azimuth"])
        self.assertEqual(self.by_id["P2657654"]["azimuth"], 45)
        self.assertEqual(self.by_id["P759038"]["azimuth"], 90)
        self.assertEqual(self.by_group["P355520"]["flags"], "dates")
        for key in ["P165511", "P165512", "P707028", "P301294", "P301295", "W244798"]:
            self.assertEqual(self.by_id[key]["group_id"], key)
        mapped = [p["id"] for p in self.rows if p["group_id"]]
        self.assertCountEqual(mapped, [k for g in self.groups for k in g["member_ids"].split()])
        self.assertEqual(len(self.groups), len(self.by_group))
        for g in self.groups:
            for k in g["member_ids"].split():
                p = self.by_id[k]
                self.assertEqual(g["id"], p["group_id"])
                self.assertLessEqual(g["year_from"], p["year_from"])
                self.assertGreaterEqual(g["year_to"], p["year_to"])

    def test_public_table_and_sqlite(self):
        links = read_csv("publications.csv")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            atlas.write_csv(path / "preview.csv", self.groups)
            self.assertEqual((path / "preview.csv").read_bytes(), (ROOT / "base/atlas.csv").read_bytes())
            atlas.write_map(path / "preview.geojson", self.groups)
            geo = json.loads((path / "preview.geojson").read_text("utf-8"))
            self.assertEqual(len(geo["features"]), len(self.groups))
            self.assertIn("PastVu", geo["attribution"])
            for p in geo["features"]:
                g = self.by_group[p["id"]]
                self.assertEqual(p["geometry"]["coordinates"], [g["lon"], g["lat"]])
        db = sqlite3.connect(":memory:")
        try:
            atlas.install(db, self.rows, self.groups, atlas.publications(self.rows, links))
            self.assertEqual(db.execute("SELECT COUNT(*) FROM atlas_documented").fetchone()[0],
                             len(read_csv("documented.csv")) + len(read_csv("archival-scenes.csv")))
            n = db.execute("SELECT COUNT(*) FROM rgakfd_mapped WHERE archive_id='R267398'").fetchone()[0]
            self.assertEqual(n, 2)
            self.assertEqual(db.execute("SELECT DISTINCT author_original FROM rgakfd_mapped "
                                        "WHERE archive_id='R256762'").fetchall(), [("Великжанин Леонид Андреевич",)])
            self.assertFalse(db.execute("SELECT archive_id FROM rgakfd_review JOIN rgakfd_links USING(archive_id)").fetchall())
            self.assertEqual(db.execute("SELECT COUNT(*) FROM rgakfd_index").fetchone()[0], len(read_csv("rgakfd-index.csv")))
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "sites.geojson"
                atlas.rgakfd.write_review(db, out)
                sites = json.loads(out.read_text("utf-8"))["features"]
                self.assertEqual(len(sites), db.execute("SELECT COUNT(*) FROM rgakfd_review").fetchone()[0])
                for s in sites:
                    self.assertTrue(inside(*s["geometry"]["coordinates"]))
                    self.assertEqual(s["properties"]["status"], "review")
                    self.assertIsNone(s["properties"]["record_ids"])
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone(), ("ok",))
            self.assertEqual(db.execute("SELECT COUNT(*) FROM atlas_publications").fetchone()[0],
                             len(links) + 5238 + len(read_csv("documented.csv")) + len(read_csv("archival-scenes.csv")))
            self.assertEqual(db.execute("SELECT COUNT(DISTINCT group_id) FROM atlas_mapped").fetchone()[0],
                             len(self.groups))
            self.assertEqual(db.execute("SELECT COUNT(*) FROM atlas_notes").fetchone()[0], len(atlas.reviews()))
            self.assertFalse(db.execute("SELECT id FROM atlas WHERE lat IS NULL OR year_to>1979").fetchall())
            self.assertEqual(db.execute("SELECT COUNT(*) FROM atlas_pastvu").fetchone()[0], 5238)
            self.assertEqual(db.execute("SELECT COUNT(*) FROM atlas_placements").fetchone()[0],
                             len(read_csv("pastvu-placements.csv")))
            self.assertFalse(db.execute("""SELECT id FROM atlas_placements a
                JOIN atlas_pastvu p ON a.id='P'||p.cid
                WHERE p.lat IS NOT NULL OR p.lon IS NOT NULL OR a.lat IS NULL OR a.lon IS NULL
                      OR a.url!=p.url OR p.title!=a.title""").fetchall())
            self.assertFalse(db.execute("SELECT id FROM atlas_review WHERE group_id IS NOT NULL").fetchall())
        finally:
            db.close()


class TestCatalog(unittest.TestCase):
    def setUp(self):
        self.photo = example("photo")
        self.report = example("report")

    def test_old_smolensk(self):
        from old_smolensk import BASE, lookup

        rows = read_csv(BASE + "index.csv")
        keys = {r["post"] for r in rows}
        self.assertEqual(len(keys), len(rows))
        for r in rows:
            self.assertTrue(r["post"].isdigit())
            self.assertIn(r["period"], ("prewar", "wartime", "postwar", "mixed"))
            self.assertTrue(r["subject"].strip() and r["title_original"].strip())
            self.assertRegex(r["archive_url"],
                             r"^https://web\.archive\.org/web/\d{14}/https?://old-smolensk\.ru/\?p="
                             + r["post"] + "$")
            self.assertLessEqual(set(r["related_posts"].split()), keys - {r["post"]})
            for f in ("related_posts", "forum_posts", "pastvu_ids", "goskatalog_ids", "issue"):
                self.assertTrue(all(v.isdigit() for v in r[f].split()))
            for j in r["journal_posts"].split():
                self.assertRegex(j, r"^[a-z0-9_-]+/[0-9]+$")
        start = 4
        for ch in read_csv(BASE + "chapters.csv"):
            self.assertEqual(int(ch["first_page"]), start)
            start = int(ch["last_before_next"]) + 1
            self.assertLessEqual(set(ch["topic_leads"].split()), keys)
        self.assertEqual(start, 435)
        self.assertIn("24473", {r["post"] for r in lookup(page=224)})
        self.assertIn("18476", {r["post"] for r in lookup(page=369)})
        self.assertIn("35508", {r["post"] for r in lookup(via=("goskatalog_ids", "11217737"))})
        self.assertEqual({r["post"] for r in lookup(via=("forum_posts", "8622201"))},
                         {"3600", "13983"})
        self.assertIn("3600", {r["post"] for r in lookup(["bridge"], post="13983")})
        self.assertIn("12773", {r["post"] for r in lookup(["амелин"], period="postwar")})
        with self.assertRaises(ValueError):
            list(lookup(page=435))

    def test_slide_lists(self):
        rows = read_csv("methods/colour-slides/slides.csv")
        self.assertEqual(len(rows), 72)
        self.assertEqual(Counter(r["status"] for r in rows),
                         {"catalog": 39, "unplaced": 25, "pastvu": 3, "outside_lead": 5})
        sources = {(p["photo_id"], p["url"]) for p in read_csv("publications.csv")}
        for source, count in (("album", 64), ("forum", 21)):
            position = source + "_position"
            url = source + "_url"
            self.assertEqual(sorted(int(r[position]) for r in rows if r[position]),
                             list(range(1, count + 1)))
            for r in rows:
                self.assertEqual(bool(r[position]), bool(r[url]))
                if r[url]:
                    link(r[url])
                    if r["catalog_id"]:
                        self.assertIn((r["catalog_id"], r[url]), sources)
        for r in rows:
            self.assertTrue(r["album_position"] or r["forum_position"])
            self.assertEqual(bool(r["forum_position"]), bool(r["attachment"]))
            self.assertEqual(bool(r["catalog_id"]), r["status"] == "catalog")
            self.assertEqual(bool(r["pastvu"]), r["status"] == "pastvu")
            for url in r["other_album_urls"].split() + r["pastvu"].split():
                link(url)

    def test_montage_sources(self):
        primary = read_csv("methods/ashes/montages.csv")
        other = read_csv("methods/ashes/parallel.csv")
        atlas = {r["id"] for r in read_csv("atlas.csv")}
        self.assertEqual([int(r["a_no"]) for r in primary], list(range(1, 70)))
        self.assertEqual(sorted(int(r["b_no"]) for r in primary + other if r["b_no"]),
                         list(range(1, 51)))
        self.assertEqual(len({r["atlas_id"] for r in primary}), 68)
        self.assertEqual(primary[35]["atlas_id"], primary[39]["atlas_id"])
        for r in primary + other:
            if r["atlas_id"]:
                self.assertIn(r["atlas_id"], atlas)
            if r.get("a_no"):
                self.assertTrue(r["atlas_id"])
                self.assertGreaterEqual(int(r["samples"]), 6)
            for field in ("a_url", "b_url"):
                if r.get(field):
                    link(r[field])

    def test_examples(self):
        validate(self.photo, 99999, set(), set())
        validate(self.report, 99998, set(), set())

    def test_early_shchusev_survey(self):
        module = runpy.run_path(str(ROOT / "base/methods/shchusev-early/check.py"))
        self.assertEqual(module["check_survey"]()[:3], (12, 86, 734))

    def test_second_pass(self):
        module = runpy.run_path(str(ROOT / "base/methods/pastvu/registration.py"))
        self.assertEqual(module["verify"](), {"same": 15, "open": 12})

    def test_pastvu_reviews(self):
        pairs = read_pairs()
        reviewed = {}
        for r in pairs:
            a, b = ends(r)
            self.assertNotEqual(a, b)
            self.assertEqual(r["url_a"], f"https://pastvu.com/p/{a}")
            self.assertEqual(r["url_b"], f"https://pastvu.com/p/{b}")
            self.assertIn(r["scope"], {"mapped", "wider"})
            self.assertIn(r["relation"], {"same", "composite", "open", "separate"})
            self.assertTrue(r["review"].strip())
            self.assertNotIn(frozenset({a, b}), reviewed)
            reviewed[frozenset({a, b})] = r["relation"]
        self.assertEqual(reviewed[frozenset({301294, 301295})], "separate")
        for panel in [165511, 165512]:
            self.assertEqual(reviewed[frozenset({panel, 707028})], "composite")
        groups = components(pairs)
        self.assertEqual(Counter(map(len, groups)), {2: 199, 3: 4, 4: 1})
        self.assertEqual(len(set().union(*groups)), 414)
        self.assertEqual(BASELINE - sum(len(g) - 1 for g in groups), 4897)
        self.assertEqual(sum(map(discrepancy, pairs)), 17)
        self.assertIn({170824, 396568}, groups)
        self.assertIn({1364113, 2526478}, groups)
        self.assertEqual(reviewed[frozenset({396564, 396568})], "open")
        self.assertIn({2657654, 759038}, groups)
        self.assertNotIn({1235410, 1235411}, groups)
        for pair, relation in reviewed.items():
            if relation in {"separate", "composite"}:
                self.assertFalse(any(pair <= g for g in groups))

    def test_numeric_fields(self):
        for k, value in (("lat", 54.0), ("lat", 32.05), ("year_to", 1980),
                         ("year_from", 1950), ("radius_m", 0),
                         ("radius_m", -1), ("radius_m", False), ("radius_m", float("inf")),
                         ("azimuth", 360), ("azimuth", -1), ("lon", float("nan")),
                         ("location_class", "D"), ("interior", "true")):
            with self.subTest(field=k), self.assertRaises(ValueError):
                data = deepcopy(self.photo)
                data["photos"][0][k] = value
                validate(data, data["issue"], set(), set())

    def test_radius_bands(self):
        for value, expected in ((4.5, 10), (10, 10), (10.01, 20), (17, 20), (20, 20),
                                (80, 100), (1800, 1800), (None, None)):
            with self.subTest(radius=value):
                data = deepcopy(self.photo)
                data["photos"][0]["radius_m"] = value
                validate(data, data["issue"], set(), set())
                record, = inventory([], [data])
                self.assertEqual(record["radius_band_m"], expected)
                self.assertEqual(record["radius_m"], value)

    def test_scene_and_1970s(self):
        data = deepcopy(self.photo)
        p = data["photos"][0]
        p.update(location_class="C", radius_m=None, azimuth=None, year_from=1970, year_to=1979,
                 id=f's{data["issue"]}-old-town-01')
        validate(data, data["issue"], set(), set())
        r, = inventory([], [data])
        self.assertEqual(r["pin_type"], "scene")
        self.assertEqual(period_of(r), "postwar")
        self.assertFalse(list(select([r], directed=True)))
        self.assertFalse(list(select([r], max_radius=200)))
        self.assertEqual(list(select([r], pin="scene")), [r])
        p["azimuth"] = 0
        with self.assertRaises(ValueError):
            validate(data, data["issue"], set(), set())
        p.update(location_class="B", radius_m=135)
        validate(data, data["issue"], set(), set())
        c, = inventory([], [data])
        self.assertEqual(list(select([c], directed=True, max_radius=135)), [c])
        self.assertFalse(list(select([c], max_radius=134)))
        for start, end, period in ((1930, 1940, "prewar"), (1940, 1941, "mixed"),
                                   (1941, 1945, "wartime"), (1945, 1946, "mixed"),
                                   (1946, 1979, "postwar")):
            self.assertEqual(period_of(dict(year_from=start, year_to=end)), period)

    def test_view_filters(self):
        rows = list(inventory(check()[0], []))
        groups = [list(select(rows, view=v)) for v in ("aerial", "ground", "interior")]
        self.assertEqual(len(rows), sum(map(len, groups)))
        self.assertTrue(all(groups))
        self.assertTrue(all(p["aerial"] and not p["interior"] for p in groups[0]))
        self.assertTrue(all(not p["interior"] and not p["aerial"] for p in groups[1]))
        self.assertTrue(all(p["interior"] and not p["aerial"] for p in groups[2]))
        data = deepcopy(self.photo)
        photo = data["photos"][0]
        record, = inventory([], [data])
        self.assertFalse(record["aerial"])
        photo.update(aerial=True, interior=False, location_class="C", radius_m=None, azimuth=None)
        validate(data, data["issue"], set(), set())
        record, = select(inventory([], [data]), view="aerial", pin="scene")
        self.assertTrue(record["aerial"])
        for aerial, interior in [(True, True), (1, False), ("false", False), (None, False)]:
            photo.update(aerial=aerial, interior=interior)
            with self.assertRaises(ValueError):
                validate(data, data["issue"], set(), set())

    def test_period_summary(self):
        rows = list(inventory(check()[0], []))
        with (ROOT / "base" / "periods.csv").open(encoding="utf-8") as f:
            table = list(csv.DictReader(f))
        self.assertEqual(len(table), 5)
        for tag, t in zip(("prewar", "wartime", "postwar", "mixed", None), table):
            sub = list(select(rows, period=tag))
            self.assertEqual(len(sub), int(t["additional_photos"]))
            self.assertEqual(len(list(select(sub, pin="scene"))), int(t["scene"]))
            self.assertEqual(len(list(select(sub, directed=True))), int(t["with_bearing"]))

    def test_radius_totals(self):
        base, _ = check()
        with (ROOT / "base" / "decades.csv").open(encoding="utf-8") as f:
            totals = list(csv.DictReader(f))
        self.assertEqual(int(totals[-1]["additional_photos"]), len(base))
        for t in totals:
            period = t["period"]
            rows = [p for p in base if period == "Total" or
                    (p["decade"] or "Multiple decades") == period]
            self.assertEqual(len(rows), int(t["additional_photos"]))
            self.assertEqual(len(rows), sum(int(t[k]) for k in
                             ("band_10m", "band_20m", "wider", "unmeasured", "scene")))
            for b in ("10", "20"):
                self.assertEqual(sum(p["radius_band_m"] == b for p in rows),
                                 int(t["band_" + b + "m"]))

    def test_fields(self):
        for k, value in (("url", "file:///test"), ("controls", []),
                         ("controls", [self.photo["photos"][0]["url"]]),
                         ("evidence", " "), ("id", "invalid"),
                         ("url", "https://example.org/?token=test"),
                         ("url", "https://pastvu.com/p/1539956")):
            with self.subTest(field=k), self.assertRaises(ValueError):
                data = deepcopy(self.photo)
                data["photos"][0][k] = value
                validate(data, data["issue"], set(), set())
        with self.assertRaises(ValueError):
            json.loads('{"lat":42,"lat":43}', object_pairs_hook=unique)

    def test_duplicate(self):
        p = self.photo["photos"][0]
        with self.assertRaises(ValueError):
            validate(self.photo, 99999, set(), {(p["url"], p["locator"].casefold())})
        with self.assertRaises(ValueError):
            validate(self.photo, 99999, {p["id"]}, set())

    def test_streets(self):
        for name in ("Хауптштрассе", "Hauptstrasse", "Hauptstraße", "Haupt-Strasse",
                     "Sovetskaya ulitsa", "Советская улица"):
            self.assertIn("2", [r["row"] for r in streets(name)], name)
        self.assertEqual(streets("Brueckenstrasse"), streets("Brückenstraße"))
        self.assertIn("144", [r["row"] for r in streets("Brückenstraße")])
        self.assertEqual(len(streets("Kommandanturplatz")), 4)
        self.assertEqual(streets(""), [])
        self.assertTrue(any(x["reading_uncertain"] == "true" for x in streets("Rathausstrasse")))

    def test_albums(self):
        self.assertEqual(album_topics("https://pastvu.com/p/23031"), [])
        for term in ("12862/1", "som 12862/1", "СОМ 12863/1", "Press House", "6609965",
                     "https://pastvu.com/p/230318"):
            with self.subTest(term=term):
                result = album_topics(term)
                self.assertEqual(len(result), 1)
                self.assertEqual(result[0]["som_12863"], "СОМ 12863/1")
        self.assertEqual(album_topics("12862/8")[0]["som_12863"], "СОМ 12863/10")
        self.assertEqual(album_topics("12863/71")[0]["som_12862"], "")
        self.assertIn("12862/12", album_topics("12863/16")[0]["identified_as_design"])
        self.assertEqual(album_topics(""), [])
        with (ROOT / "base" / "construction-index.csv").open(encoding="utf-8") as f:
            entries = list(csv.DictReader(f))
        for num, size in (("12862", 87), ("12863", 100)):
            ids = [r["som_" + num] for r in entries if r["som_" + num]]
            self.assertCountEqual(ids, [f"СОМ {num}/{n+1}" for n in range(size)])
        links = [r[k] for r in entries for k in ("entry_12862", "entry_12863") if r[k]]
        self.assertEqual(len(set(links)), 187)
        for r in entries:
            if r["entry_linked_from_pastvu"]:
                self.assertIn(r["entry_linked_from_pastvu"], (r["som_12862"], r["som_12863"]))
            if r["parallel_ok_publication"] or r["entry_linked_from_pastvu"]:
                self.assertTrue(r["compare_pastvu"].startswith("https://pastvu.com/p/"))

    def test_construction_prints(self):
        topics = read_csv("construction-index.csv")
        index = {x["som_12863"]: x for x in topics}
        prints = read_csv("methods/construction/prints.csv")
        self.assertEqual(len(prints), 187)
        for key in ("inventory", "catalog_id", "register_number"):
            self.assertEqual(len({x[key] for x in prints}), len(prints))
        self.assertEqual(sum(x["design"] == "true" for x in prints), 13)
        self.assertEqual(sum(bool(x["cited_by_pastvu"]) for x in prints), 11)
        for x in prints:
            topic = index[x["topic"]]
            album = x["inventory"][4:9]
            self.assertEqual(topic["som_" + album], x["inventory"])
            self.assertEqual(topic["entry_" + album], x["source"])
            self.assertTrue(x["source"].endswith("=" + x["catalog_id"]))
            self.assertEqual(x["design"] == "true",
                             x["inventory"] in topic["identified_as_design"].split(" & "))
            if x["cited_by_pastvu"]:
                self.assertEqual(x["cited_by_pastvu"], topic["compare_pastvu"])
                self.assertEqual(x["inventory"], topic["entry_linked_from_pastvu"])
        for term in ("СОМ 12862/ 8", "6357291", "Механический цех", "ER025"):
            rows = album_topics(term)
            self.assertEqual([x["som_12863"] for x in rows], ["СОМ 12863/10"])
            self.assertEqual([x["finish"] for x in rows[0]["prints"]], ["matte", "glossy"])
            self.assertEqual(len(rows[0]["reprints"]), 2)

    def test_liberation_comparisons(self):
        prefix = "methods/liberation/"
        refs = {r["reference"]: r for r in read_csv(prefix + "references.csv")}
        credits = {r["pastvu"] for r in read_csv("book-index.csv")
                   if r["book"] == "liberation"}
        self.assertEqual(len(refs), 53)
        self.assertEqual({r["pastvu"] for r in refs.values() if r["album_credit"] == "true"},
                         credits)
        objects = {r["inventory"]: r["url"] for r in read_csv("museum-index.csv")}
        reviewed = {(r["pastvu"], r["external_id"], r["url"])
                    for r in read_csv("overlap.csv") if r["check"] == "reviewed"}
        pairs = read_csv(prefix + "comparisons.csv")
        index = {(r["reference"], r["copy"]): r for r in pairs}
        self.assertEqual(len(pairs), len(index))
        self.assertEqual(len(index), 315)
        self.assertEqual(len({j for k, j in index}), len(index))
        counts = Counter(k for k, j in index)
        for ref, r in refs.items():
            self.assertEqual(r["pastvu"], "https://pastvu.com/p/" + ref[1:])
            self.assertEqual(counts[ref], int(r["comparisons"]))
            self.assertEqual([objects[n] for n in r["museum_leads"].split(" / ") if n],
                             r["catalog_urls"].split())
            self.assertTrue(r["evidence"])
        for (ref, copy), pair in index.items():
            url = refs[ref]["pastvu"]
            self.assertEqual(pair["reference_url"], url)
            self.assertIn((url, copy, pair["copy_url"]), reviewed)
            self.assertTrue(0 < int(pair["inliers"]) <= int(pair["candidate_pairs"]))
        ties = Counter()
        for row in read_csv(prefix + "ties.csv"):
            key = row["reference"], row["copy"]
            pair = index[key]
            ties[key] += 1
            for point, image in (("ref", "reference"), ("copy", "copy")):
                self.assertTrue(0 <= float(row["x_" + point]) < 405)
                self.assertTrue(0 <= float(row["y_" + point]) < int(pair[image + "_height"]))
        self.assertEqual(set(ties), set(index))
        self.assertTrue(all(8 <= n <= 16 for n in ties.values()))
        seed = {r["id"] for r in read_csv("photos.csv")}
        self.assertTrue({"K935282", "UO244_78a"} <= seed)
        self.assertTrue(seed.isdisjoint(copy for ref, copy in index))

    def test_construction_comparisons(self):
        pairs = read_csv("methods/construction/comparisons.csv")
        self.assertEqual(len(pairs), 150)
        reviewed = {(x["pastvu"], x["external_id"], x["url"])
                    for x in read_csv("overlap.csv") if x["check"] == "reviewed"}
        index = {x["som_12863"]: x for x in read_csv("construction-index.csv")}
        by_pair = {(x["reference"], x["copy"]): x for x in pairs}
        self.assertEqual(len(by_pair), len(pairs))
        self.assertEqual(len({r["reference"] for r in pairs}), 73)
        self.assertEqual(len({r["copy"] for r in pairs}), 150)
        for (ref, copy), pair in by_pair.items():
            entry = index[pair["topic"]]
            self.assertLessEqual(int(pair["inliers"]), int(pair["candidate_pairs"]))
            self.assertTrue(0 < float(pair["hull_fraction"]) <= 1)
            if ref.startswith("P"):
                self.assertEqual(pair["reference_url"], "https://pastvu.com/p/" + ref[1:])
                self.assertEqual(pair["reference_url"], entry["compare_pastvu"])
                self.assertIn((pair["reference_url"], copy, pair["copy_url"]), reviewed)
            else:
                self.assertTrue(ref.startswith("O"))
                self.assertFalse(entry["compare_pastvu"])
            if copy.startswith("ER"):
                self.assertEqual(int(copy[2:]), int(pair["position"]))
        counts = Counter()
        for row in read_csv("methods/construction/ties.csv"):
            key = row["reference"], row["copy"]
            pair = by_pair[key]
            counts[key] += 1
            for field, height in (("ref", "reference_height"), ("copy", "copy_height")):
                self.assertTrue(0 <= float(row["x_" + field]) < 405)
                self.assertTrue(0 <= float(row["y_" + field]) < int(pair[height]))
        self.assertEqual(set(counts), set(by_pair))
        self.assertTrue(all(8 <= n <= 16 for n in counts.values()))

    def test_karta_accessions(self):
        rows = read_csv("methods/karta/index.csv")
        keys = {r["accession"] for r in rows}
        self.assertEqual(len(keys), len(rows))
        self.assertEqual(keys, {f"OK_0260_{n:03}" for n in range(27, 122)
                                if n not in (38, 39, 40)})
        self.assertEqual(len({r["source"] for r in rows}), len(rows))
        pubs = {(r["publication_id"], r["url"]): r["photo_id"]
                for r in read_csv("publications.csv")}
        matches = {(r["external_id"], r["pastvu"]) for r in read_csv("overlap.csv")
                   if r["check"] == "reviewed" and r["collection"] == "karta"}
        checked = set()
        for row in rows:
            ref = row["source_id"]
            link(row["source"])
            self.assertIn(f',{ref[1:]},zdjecie.html', row["source"])
            self.assertIn(row["status"], {"mapped", "pastvu", "unplaced", "other_city_likely"})
            self.assertEqual(row["exposure_id"], pubs.get((ref, row["source"]), ""))
            self.assertEqual(row["status"] == "mapped", bool(row["exposure_id"]))
            self.assertEqual(row["status"] == "pastvu", bool(row["pastvu_urls"]))
            for url in row["pastvu_urls"].split():
                link(url)
                checked.add((ref, url))
        self.assertEqual(checked, matches)
        self.assertIn(("F140131", "https://pastvu.com/p/714872"), checked)

    def test_reference_search(self):
        self.assertEqual(len(reference_rows("Amelin", books=True)), 122)
        self.assertEqual(len(reference_rows("Смоленск освобождённый", books=True)), 46)
        self.assertEqual(reference_rows("  "), [])
        self.assertEqual(reference_rows("1148142"), reference_rows("P1148142"))
        target = "https://pastvu.com/p/1148142"
        for q in ["O870670133272", "870670133272",
                  "https://ok.ru/smolenskgu/album/55711652970520/870670133272"]:
            self.assertIn(target, {r["pastvu"] for r in reference_rows(q)})
        self.assertEqual(reference_rows("246720", books=True)[0]["first_year"], "1948")

    def test_pastvu_reference_urls(self):
        page = "https://pastvu.com/p/231104"
        self.assertEqual(reference_rows(page), reference_rows("P231104"))
        self.assertEqual([r["external_id"] for r in reference_rows(page + " ok")], ["O881623562520"])
        self.assertEqual(reference_rows("https://pastvu.com/p/17524", books=True), [])
        self.assertEqual(reference_rows("https://pastvu.com/p/175240", books=True)[0]["book"], "ethnography")

    def test_reference_tables(self):
        books = read_csv("book-index.csv")
        cited = Counter(r["book"] for r in books)
        self.assertEqual(cited, {"occupation": 122, "liberation": 46, "ethnography": 75,
                                 "return": 271, "greetings": 366, "photographers": 30,
                                 "anniversary": 51, "provincial": 53})
        seen = set()
        counts = Counter()
        seed = {r["publication_id"] for r in read_csv("publications.csv")}
        for r in read_csv("overlap.csv"):
            k = (r["pastvu"], r["external_id"])
            self.assertNotIn(k, seen)
            seen.add(k)
            self.assertNotIn(r["external_id"], seed)
            self.assertIn(r["check"], {"close", "reviewed", "possible"})
            self.assertTrue(r["locator"] and r["collection"])
            self.assertTrue(r["pastvu"].startswith("https://pastvu.com/p/"))
            self.assertNotIn("photos.google.com", r["url"])
            link(r["url"])
            counts[r["pastvu"]] += 1
        for r in books:
            self.assertTrue(r["topics"] and r["book_original"])
            self.assertEqual(counts[r["pastvu"]], int(r["overlap_links"]))
            self.assertLessEqual(int(r["first_year"]), int(r["last_year"]))
            for u in r["catalog_urls"].split():
                link(u)

    def test_museum_index(self):
        for series, total in [("19", 11), ("79", 11), ("94", 5), ("365", 2),
                              ("668", 1), ("819", 33), ("875", 26), ("1478", 33),
                              ("1544", 5), ("3416", 8), ("3590", 1), ("4111", 21),
                              ("4834", 52), ("4995", 17), ("5020", 18), ("5067", 7),
                              ("5071", 21), ("5073", 53), ("5214", 6), ("5661", 89),
                              ("5871", 13), ("5914", 1), ("6031", 21), ("6163", 13),
                              ("6172", 6), ("7626", 5), ("9243", 70), ("9244", 34),
                              ("9725", 5), ("9938", 8), ("10206", 1), ("10486", 1),
                              ("11960", 8), ("12534", 1), ("13021", 7), ("13226", 1),
                              ("13282", 23), ("13765", 49), ("13810", 7), ("14392", 84),
                              ("14484", 14), ("14533", 74), ("14538", 220), ("14620", 5),
                              ("14923", 12), ("14947", 475), ("14948", 293), ("15494", 86),
                              ("15744", 10), ("16799", 13), ("16871", 4), ("17082", 27),
                              ("18514", 11), ("18619", 5), ("18623", 1), ("18690", 13),
                              ("18696", 42), ("19089", 1), ("19117", 2), ("19210", 8),
                              ("19262", 3), ("19530", 10), ("19904", 4), ("20280", 34),
                              ("20362", 23), ("20406", 1), ("20809", 6), ("21089", 19),
                              ("21425", 41), ("21633", 1), ("21903", 1), ("22378", 3),
                              ("22564", 45), ("22932", 3), ("25848", 16), ("26853", 5),
                              ("27141", 2), ("27334", 1), ("30089", 115), ("30116", 1),
                              ("30732", 1), ("31299", 1), ("31652", 3), ("34554", 1),
                              ("34681", 12), ("35259", 2), ("35579", 1), ("35589", 1),
                              ("35776", 18), ("35799", 2), ("36357", 367), ("36519", 31),
                              ("36644", 16), ("36792", 82), ("36887", 90), ("37179", 42),
                              ("37196", 45), ("37926", 1), ("38050", 21), ("38106", 14),
                              ("38109", 11), ("38953", 8), ("41496", 3), ("43812", 1),
                              ("45094", 16), ("47961", 9), ("74154", 2), ("80787", 2),
                              ("81292", 115), ("89430", 10), ("96309", 1), ("XII", 33),
                              ("MMKP", 7), ("VIEM", 3)]:
            self.assertEqual(len(museum_items(series)), total)
        self.assertEqual(museum_items("СОМ 14533/41")[0]["cited_by_pastvu"], "https://pastvu.com/p/787951")
        self.assertEqual(museum_items("ГНИМА ОФ-5661/175")[0]["compare_pastvu"], "https://pastvu.com/p/784271")
        self.assertEqual(museum_items("30089/111")[0]["catalog_id"], "21951146")
        self.assertIn("30089/133", museum_items("21951026")[0]["related_items"].split())
        self.assertEqual(len(museum_items("5661/245–256")), 12)
        self.assertEqual(len(museum_items("SMZ KP 30089/114-132")), 19)
        self.assertEqual(len(museum_items("30089/1")), 0)
        self.assertEqual(len(museum_items("30089/11")), 1)
        self.assertEqual(len(museum_items("5661/210-208")), 0)
        self.assertEqual(len(museum_items("Rogachev")), 28)
        self.assertEqual(len(museum_items("Dorokhov")), 45)
        self.assertEqual(len(museum_items("22564/12-22")), 11)
        self.assertEqual(museum_items("38050/11"), [])
        self.assertEqual(museum_items("38050/17")[0]["compare_pastvu"], "https://pastvu.com/p/402576")
        self.assertEqual(museum_items("22564/4")[0]["cited_by_pastvu"], "")
        self.assertEqual(museum_items("14948/74")[0]["cited_by_pastvu"], "https://pastvu.com/p/2662450")
        self.assertEqual(len(museum_items("SOM 14948/85–114")), 30)
        self.assertIn("https://pastvu.com/p/1283497", museum_items("14948/106")[0]["compare_pastvu"].split())
        runs = museum_items("14948/190")[0]["related_items"].split()
        self.assertTrue({"14948/202", "14948/214"}.issubset(runs))
        self.assertTrue(museum_items("Rossiya"))
        self.assertEqual(museum_items(" "), [])

    def test_occupation_print_links(self):
        rows = museum_items("13282") + museum_items("35776")
        self.assertEqual(len(rows), 41)
        self.assertEqual(len({r["catalog_id"] for r in rows}), 41)
        self.assertTrue(all(r["issue"] == "27" for r in rows))
        self.assertIn("35776/2", museum_items("13282/12")[0]["related_items"].split())
        self.assertIn("13282/12", museum_items("35776/2")[0]["related_items"].split())
        self.assertIn("St John", museum_items("13282/10")[0]["check_edition"])
        self.assertEqual(museum_items("13282/3")[0]["lat"], "")
        self.assertEqual(museum_items("17082/1")[0]["lat"], "")
        self.assertEqual(len(museum_items("17082/24")[0]["cited_by_pastvu"].split()), 2)
        self.assertIn("18514/29", museum_items("18514/41")[0]["related_items"].split())
        self.assertIn("256682", museum_items("18514/19")[0]["bibliography"])

    def test_occupation_print_register(self):
        prints = read_csv("methods/postcards/prints.csv")
        self.assertEqual([int(r["position"]) for r in prints], list(range(1, 35)))
        self.assertEqual(Counter(r["status"] for r in prints),
                         {"catalog": 10, "pastvu": 22, "unplaced": 2})
        self.assertEqual(len({r["url"] for r in prints}), len(prints))
        urls = {r["url"]: r["photo_id"] for r in read_csv("publications.csv")}
        objects = {r["series"] + "/" + r["item"]: r for r in read_csv("museum-index.csv")}
        candidates = set()
        for r in prints:
            self.assertEqual(bool(r["photo_id"]), r["status"] == "catalog")
            self.assertEqual(bool(r["same_view_pastvu"]), r["status"] == "pastvu")
            if r["photo_id"]:
                self.assertEqual(urls[r["url"]], r["photo_id"])
            for p in r["same_view_pastvu"].split():
                self.assertRegex(p, r"^https://pastvu\.com/p/[0-9]+$")
            candidates.update(r["compare_museum_only"].split())
        self.assertEqual(len(candidates), 121)
        self.assertFalse(prints[9]["compare_museum_only"])
        pairs = read_csv("methods/postcards/square.csv")
        self.assertEqual(len(pairs), 17)
        reviewed = {(r["pastvu"], r["external_id"], r["url"], r["locator"])
                    for r in read_csv("overlap.csv") if r["check"] == "reviewed"}
        for row in pairs:
            self.assertIn((row["pastvu"], row["publication"], row["url"], row["locator"]), reviewed)
            if row["pastvu"].endswith("/863588"):
                self.assertFalse(row["compare_museum_only"])
            candidates.update(row["compare_museum_only"].split())
        self.assertEqual(len(candidates), 126)
        self.assertEqual({key for key in candidates if key.startswith("14620/")},
                         {f"14620/{i}" for i in [1, 2, 4, 6, 9]})
        for i in [1, 2, 4, 6, 9]:
            obj = objects[f"14620/{i}"]
            self.assertIn("Кенигсберга", obj["author_original"])
            self.assertIn("1941-1943", obj["date_original"])
        self.assertIn("14620/4", objects["13810/7"]["related_items"].split())
        self.assertEqual(objects["11960/31"]["lat"], "")
        self.assertEqual(objects["18619/5"]["date_original"], "1971 г.")
        self.assertTrue(candidates <= objects.keys())
        for n in range(1, 13):
            first = objects[f"14923/{n}"]
            second = objects[f"13282/{n}"]
            self.assertIn(f"13282/{n}", first["related_items"].split())
            self.assertIn(f"14923/{n}", second["related_items"].split())
            for row in (first, second):
                a, b = map(float, row["dimensions_original"].replace(",", ".").split("х"))
                self.assertEqual(a < b, n < 9)
        self.assertNotEqual(objects["14923/10"]["place"], objects["13282/10"]["place"])
        self.assertIn("760134", objects["13021/2"]["bibliography"])
        self.assertEqual(objects["38109/3"]["lat"], "")
        self.assertIn("Берлин", objects["38109/3"]["production_place_original"])

    def test_fair_1912(self):
        items = museum_items("КМ ОФ-365/27–66")
        self.assertEqual(items, museum_items("KM OF-365"))
        self.assertEqual([r["catalog_id"] for r in items], ["12284925", "12303794"])
        self.assertEqual(museum_items("СОМ 22378/2")[0]["place"], items[0]["place"])
        self.assertFalse(museum_items("СОМ 22378/3")[0]["lat"])
        self.assertEqual(len([r for r in items if r["lat"]]), 2)
        cards = {r["cid"] for r in read_csv("pastvu-placements.csv")
                 if "Molokhovskaya" in r["place"] and "exhibition" in r["place"]}
        self.assertEqual(cards, {str(n) for n in [1904195, *range(1904197, 1904203)]})

    def test_independent_postcard_registers(self):
        rows = [r for r in museum_items("*") if r["issue"] == "70"]
        self.assertEqual(len(rows), 22)
        self.assertEqual(sum(bool(r["lat"]) for r in rows), 19)
        self.assertEqual(museum_items("ММКП 1217–1219"), museum_items("MMKP/1217-1219"))
        self.assertEqual(museum_items("ММКП 1241")[0]["catalog_id"], "23452797")
        self.assertEqual(museum_items("ВИЭМ КП 46"), museum_items("VIEM/46"))
        self.assertEqual(museum_items("ВИЭМ КП 45")[0]["location_status"], "street_only")
        self.assertEqual(museum_items("ММКП 1151")[0]["location_status"], "check_medium")
        self.assertEqual(museum_items("ММГ К-3416/7-8"), museum_items("3416/7-8"))
        self.assertEqual(museum_items("РОМК КП 18623/8")[0]["register_id"],
                         museum_items("22527846")[0]["register_id"])
        self.assertEqual(museum_items("КХИМ-3590/28")[0]["catalog_id"], "8945282")
        self.assertEqual(museum_items("ВКМ 21633/7")[0]["catalog_id"], "14451622")
        self.assertEqual(museum_items("ГИММЗ КП 12534/44")[0]["catalog_id"], "8210374")
        items = museum_items("3416")
        self.assertEqual(len({r["title_original"] for r in items}), 1)
        self.assertFalse(items[5]["lat"])
        self.assertEqual([r["date_original"] for r in items], ["1958 год"] * 7 + ["1959 год"])

    def test_kaliningrad_inventory(self):
        items = museum_items("КГОМ1-9725/79–85")
        self.assertEqual(items, museum_items("FN-5509–5515"))
        self.assertEqual(items, museum_items("KGOM1-9725/79-85"))
        self.assertEqual([r["item"] for r in items], ["79", "81", "85"])
        self.assertEqual(items[:1], museum_items("ФН-5509"))
        self.assertEqual(museum_items("ФН-550"), [])
        self.assertEqual(museum_items("КГОМ1-19210/1")[0]["cited_by_pastvu"],
                         "https://pastvu.com/p/1291513")
        self.assertIn("6031/46", items[0]["related_items"].split())
        self.assertIn("9725/79", museum_items("6031/46")[0]["related_items"].split())
        self.assertEqual(items[1]["lat"], "")
        self.assertEqual(items[2]["issue"], "59")
        self.assertIn(items[2], museum_items("Arkashev"))

    def test_st_petersburg_inventory(self):
        both = museum_items("XII-2070–2071")
        self.assertEqual([r["catalog_id"] for r in both], ["22021987", "22021969"])
        self.assertEqual(both[0]["cited_by_pastvu"], "")
        self.assertIn("1078114", both[1]["cited_by_pastvu"])
        self.assertEqual(museum_items("ГМИ СПб Инв.№-XII-2079 ф"), museum_items("XII/2079"))
        self.assertEqual(museum_items("ГМИ СПб 192519"), museum_items("GMI SPb XII-2079"))
        self.assertEqual(museum_items("XII-2070-2069"), [])
        self.assertEqual(museum_items("XII-207"), [])
        self.assertIn("20362/3", museum_items("XII-2079")[0]["related_items"].split())
        self.assertIn("XII/2079", museum_items("20362/3")[0]["related_items"].split())
        self.assertEqual(museum_items("20362/16")[0]["catalog_ids"], "O885403148313")

    def test_museum_provenance(self):
        self.assertEqual(museum_items("21951529")[0]["catalog_ids"], "C96147107")
        self.assertEqual(museum_items("C96147107")[0]["item"], "9")
        self.assertEqual(museum_items("СМЗ КП 36519/1")[0]["catalog_ids"], "HKV001")
        self.assertEqual(museum_items("СМЗ КП 36519/8")[0]["catalog_ids"], "HKV004")
        self.assertIn("36357/291", museum_items("36357/144")[0]["related_items"].split())
        self.assertEqual(museum_items("36357/255"), [])
        self.assertEqual(museum_items("СОМ 13765/37")[0]["cited_by_pastvu"], "https://pastvu.com/p/1134572")
        self.assertEqual(museum_items("6031/47")[0]["cited_by_pastvu"], "")
        self.assertEqual(museum_items("6031/47")[0]["mentioned_by_pastvu"], "https://pastvu.com/p/231185")
        self.assertIn("6031", {r["series"] for r in museum_items("P231185")})
        self.assertEqual(museum_items("P23118"), [])
        self.assertEqual(museum_items("https://pastvu.com/p/166678"), [])
        self.assertEqual(museum_items("https://pastvu.com/p/1666787"), museum_items("P1666787"))
        self.assertEqual(museum_items("Savin"), museum_items("Савин"))
        self.assertEqual(len(museum_items("Savin")), 34)
        published = {(p["photo_id"], p["url"]) for p in read_csv("publications.csv")}
        for r in read_csv("museum-index.csv"):
            for key in r["catalog_ids"].split():
                self.assertIn((key, r["url"]), published)
            for name in ("cited_by_pastvu", "mentioned_by_pastvu", "compare_pastvu", "bibliography"):
                for u in r[name].split():
                    link(u)

    def test_liberation_series(self):
        rally = museum_items("City liberation rally")
        self.assertEqual(len(rally), 10)
        self.assertEqual({r["issue"] for r in rally}, {"38"})
        self.assertEqual(museum_items("9243/45")[0]["mentioned_by_pastvu"], "https://pastvu.com/p/246306")
        self.assertIn("6031/49", museum_items("9243/48")[0]["related_items"].split())
        self.assertEqual(museum_items("СОМ 9244/ 17")[0]["catalog_id"], "6611153")
        self.assertEqual(museum_items("9243/25-26"), [])

        early = museum_items("9938/2")[0]
        self.assertFalse(museum_review(early))
        self.assertEqual(early["catalog_id"], "6611661")
        self.assertEqual(early["description_role"], "original")
        self.assertIn("21425/23", early["related_items"].split())
        self.assertFalse(museum_items("20809/3")[0]["lat"])
        self.assertIn("20809/11", museum_items("20809/1")[0]["related_items"].split())
        other = museum_items("21425/41")[0]
        self.assertEqual(other["catalog_id"], "12534260")
        self.assertEqual(other["cited_by_pastvu"], "https://pastvu.com/p/354109")
        self.assertIn("21425/18", other["related_items"].split())
        self.assertIn("V. I. Shchegolev", museum_items("21425/23")[0]["check_edition"])
        self.assertEqual(museum_items("21425/5")[0]["catalog_ids"], "O5382341170712")
        self.assertIn("46362830", museum_items("21425/37")[0]["bibliography"])
        self.assertEqual(museum_items("ГНИМА ОФ-5214/39")[0]["mentioned_by_pastvu"], "https://pastvu.com/p/211410")
        self.assertEqual(museum_items("GNIMA OF-5067/5")[0]["catalog_id"], "10991545")

    def test_early_architectural_surveys(self):
        self.assertEqual(len(museum_items("GNIMA OF-5073/40-52")), 13)
        self.assertEqual({r["issue"] for r in museum_items("5073/40-52")}, {"18"})
        self.assertEqual(museum_items("5073/39")[0]["place"], museum_items("5661/257")[0]["place"])
        self.assertIn("Вознесенский", museum_items("5073/39")[0]["title_original"])
        self.assertIn("785359", museum_items("5071/7")[0]["cited_by_pastvu"])
        self.assertEqual(museum_items("5071/9")[0]["lat"], "")
        self.assertEqual(museum_items("4995/636")[0]["location_status"], "check_medium")
        self.assertIn("1913", museum_items("1544/177")[0]["check_edition"])
        self.assertEqual(museum_items("1544/177")[0]["location_status"],"place_pending")

    def test_postcard_runs(self):
        items = {int(r["item"]): r for r in read_csv("museum-index.csv") if r["series"] == "14948"}
        rows = read_csv("methods/postcards/editions.csv")
        pastvu = {r["url"] for r in read_csv("pastvu.csv")}
        for year, count in (("1958", 33), ("1959", 37), ("1962", 15)):
            wanted = {k for k, r in items.items() if r["date_original"].startswith(year)
                      and "открыт" in r["title_original"].lower()}
            seen = []
            for row in rows:
                self.assertTrue(set(row["compare_pastvu"].split()) <= pastvu)
                for k in map(int, row["items_" + year].split()):
                    seen.append(k)
                    self.assertEqual(items[k]["topic"], row["topic"])
            self.assertCountEqual(seen, wanted)
            self.assertEqual(len(seen), count)
        for k in range(190, 202):
            self.assertEqual({items[k + j]["topic"] for j in (0, 12, 24)}, {items[k]["topic"]})
        for i in range(18, 26):
            self.assertEqual(items[i]["title_original"], items[i + 243]["title_original"])
            self.assertIn("specifies color", items[i + 243]["check_edition"])
        for i in range(92, 100):
            self.assertIn(f"14948/{i + 194}", items[i]["related_items"].split())
            self.assertIn(f"14948/{i}", items[i + 194]["related_items"].split())

    def test_postcard_editions(self):
        occupation, = museum_items("СОМ 14947/192")
        self.assertEqual(occupation["catalog_id"], "6610463")
        self.assertEqual(occupation["inventory_code"], "Ф/ 560")
        self.assertEqual(occupation["production_place_original"], "Германия")
        self.assertIn("фототипия", occupation["technique_original"])
        self.assertIn(occupation, museum_items("Ф/560"))
        museum_run = museum_items("Ф/ 266–286")
        self.assertEqual(len(museum_run), 21)
        self.assertEqual(museum_run[0]["item"], "293")
        self.assertEqual(museum_run[-1]["item"], "1")
        self.assertEqual({q["series"] for q in museum_run}, {"14947"})
        self.assertIn(occupation, museum_items("germany collotype"))
        self.assertIn("13282/20", occupation["related_items"].split())
        self.assertIn("14947/192", museum_items("35776/8")[0]["related_items"].split())
        self.assertEqual(museum_items("14538/79")[0]["location_status"], "check_medium")
        self.assertEqual(museum_items("14538/14")[0]["location_status"], "outside_or_boundary")
        self.assertEqual(museum_items("15744/31")[0]["place"], museum_items("14947/298")[0]["place"])
        self.assertIn("14947/298", museum_items("15744/31")[0]["related_items"].split())
        self.assertEqual(museum_items("15494/10")[0]["lat"], "")

    def test_state_historical_museum_join(self):
        group = museum_items("ГИМ 81292")
        self.assertEqual(len(group), 115)
        self.assertEqual(len(museum_items("GIM 81292/157–159")), 3)
        self.assertEqual(sum(bool(r["lat"]) for r in group), 94)
        self.assertEqual(sum(bool(r["cited_by_pastvu"]) for r in group), 12)
        self.assertEqual(sum(bool(r["mentioned_by_pastvu"]) for r in group), 10)
        self.assertEqual(museum_items("81292/69")[0]["cited_by_pastvu"], "https://pastvu.com/p/1096272")
        self.assertFalse(museum_items("81292/70")[0]["lat"])
        self.assertIn("https://catalog.shm.ru/entity/OBJECT/1784921",
                      museum_items("81292/158")[0]["bibliography"].split())
        self.assertFalse(museum_review(museum_items("81292/158")[0]))
        self.assertTrue(museum_review(museum_items("81292/103")[0]))
        self.assertEqual(museum_items("81292/152")[0]["cited_by_pastvu"], "https://pastvu.com/p/1054890")
        self.assertEqual(museum_items("89430/2041")[0]["location_status"], "check_medium")
        self.assertNotEqual(museum_items("81292/130")[0]["place"], museum_items("81292/131")[0]["place"])

    def test_museum_citations(self):
        links = read_csv("museum-citations.csv")
        keys = {(r["catalog_id"], r["pastvu_id"], r["field"]): r["relation"] for r in links}
        self.assertEqual(len(keys), len(links))
        self.assertEqual(len({k[0] for k in keys}), 327)
        self.assertEqual(len({k[1] for k in keys}), 322)
        self.assertEqual(keys["33783989", "1527688", "source"], "source")
        self.assertEqual(keys["33783991", "1527688", "description"], "other_panel")
        self.assertFalse(museum_review(museum_items("21425/4")[0]))
        self.assertTrue(museum_review(museum_items("6031/47")[0]))
        for row in links:
            self.assertTrue(row["url"].endswith("?id=" + row["catalog_id"]))
            self.assertEqual(row["pastvu_url"], "https://pastvu.com/p/" + row["pastvu_id"])
            self.assertEqual(row["field"] == "source", row["relation"] == "source")
        for r in museum_items("*"):
            for name, field, role in (("cited_by_pastvu", "source", "source"),
                                      ("mentioned_by_pastvu", "description", r["description_role"])):
                for url in r[name].split():
                    self.assertEqual(keys[r["catalog_id"], url.rsplit("/", 1)[1], field], role)
            self.assertEqual(bool(r["mentioned_by_pastvu"]), bool(r["description_role"]))

    def test_restoration_series(self):
        self.assertEqual(len(museum_items("ГНИМА НФ-ОФ-819/9781-9807")), 27)
        self.assertEqual(museum_items("GNIMA NF-OF-875/4"), museum_items("875/4"))
        self.assertEqual(len(museum_items("Shimansky")), 92)
        self.assertEqual(museum_items("Klepikov"), museum_items("Клепиков"))
        self.assertEqual(museum_items("79/49")[0]["description_role"], "original")
        self.assertEqual(museum_items("4834/980")[0]["description_role"], "other_view")
        self.assertFalse(museum_review(museum_items("79/49")[0]))
        self.assertTrue(museum_review(museum_items("4834/980")[0]))
        self.assertIn("875/4", museum_items("4834/988")[0]["related_items"].split())
        self.assertIn("5661/174", museum_items("6163/73")[0]["related_items"].split())
        self.assertFalse(museum_review(museum_items("875/12")[0]))
        self.assertEqual(museum_items("1478/17219")[0]["location_status"], "check_medium")

    def test_contemporary_history_museum(self):
        rows = [r for r in museum_items("*") if r["issue"] == "61"]
        self.assertEqual(len(rows), 71)
        self.assertEqual(sum(r["location_status"] == "scene" for r in rows), 44)
        stations = museum_items("ГЦМСИР ГИК 34681/184а–г")
        self.assertEqual(stations, museum_items("34681/184"))
        self.assertEqual([r["cited_by_pastvu"].split("/")[-1] for r in stations],
                         ["785568", "785569", "785570", "798851"])
        self.assertEqual(stations[-1]["date_original"], "1945?")
        self.assertEqual(len({r["place"] for r in stations}), 3)
        self.assertTrue(all(not museum_review(r) for r in stations))
        self.assertEqual(museum_items("34681/203а")[0]["catalog_id"], "15213130")
        self.assertEqual(museum_items("34681/203б")[0]["catalog_id"], "15212415")
        junction = museum_items("19089/4")[0]
        self.assertEqual(junction["mentioned_by_pastvu"], stations[-1]["cited_by_pastvu"])
        self.assertEqual(junction["description_role"], "related")
        self.assertTrue(museum_review(junction))
        self.assertEqual([r["location_status"] for r in museum_items("47961/114–116")],
                         ["scene", "place_pending", "place_pending"])

    def test_fortress_caption_ambiguity(self):
        self.assertIn("Gurkina", museum_items("4111/10")[0]["place"])
        self.assertEqual(museum_items("45094/33")[0]["place"], museum_items("4111/10")[0]["place"])
        self.assertFalse(museum_items("1478/5790")[0]["lat"])
        self.assertFalse(museum_items("14947/149")[0]["lat"])
        self.assertIn("Kolominskaya", museum_items("14947/151")[0]["place"])
        self.assertEqual(museum_items("25848/18")[0]["place"], museum_items("14947/171")[0]["place"])
        self.assertFalse(museum_items("45094/32")[0]["lat"])

    def test_lettered_museum_prints(self):
        group = museum_items("ГЦМСИР ГИК 26853/170")
        self.assertEqual([r["item"] for r in group], ["170а", "170б", "170в", "170г", "170д"])
        self.assertEqual(museum_items("26853/170а–д"), group)
        self.assertEqual(museum_items("26853/170б-170г"), group[1:4])
        self.assertEqual(museum_items("26853/170Г"), [group[3]])
        self.assertEqual(group[3]["catalog_id"], "10269392")
        self.assertEqual(group[4]["catalog_id"], "10269307")
        self.assertEqual(group[3]["description_role"], "related")
        self.assertFalse(group[3]["lat"])
        self.assertFalse(group[4]["lat"])
        self.assertFalse(museum_review(group[0]))
        self.assertEqual(museum_items("ДМЦ КП-7626/87")[0]["catalog_id"], "29346751")
        self.assertFalse(museum_review(museum_items("7626/87")[0]))
        self.assertEqual(museum_items("4111/2")[0]["catalog_id"], "11846661")
        self.assertTrue(museum_review(museum_items("4111/2")[0]))

    def test_early_tram(self):
        rows = read_csv("methods/tram/early/cards.csv")
        pairs = read_csv("methods/tram/early/matches.csv")
        cards = {r["publication_id"]: r for r in rows}
        self.assertEqual(len(cards), len(rows))
        self.assertEqual(Counter((r["album"], r["status"]) for r in rows), {
            ("9194", "pastvu"): 42, ("9195", "pastvu"): 17,
            ("9194", "catalog"): 1, ("9195", "catalog"): 5,
            ("9194", "unplaced"): 2, ("9195", "unplaced"): 2})
        atlas_by_member = {m: r["id"] for r in read_csv("atlas.csv") for m in r["member_ids"].split()}
        pubs = {r["publication_id"]: r["photo_id"] for r in read_csv("publications.csv")}
        reviewed = {(r["external_id"], r["pastvu"]) for r in read_csv("overlap.csv")
                    if r["check"] == "reviewed"}
        members = {r["publication_id"] for r in pairs}
        self.assertEqual(len(pairs), 73)
        self.assertEqual(len({(r["publication_id"], r["pastvu_id"]) for r in pairs}), 73)
        self.assertEqual(len({r["pastvu_id"] for r in pairs}), 71)
        self.assertEqual(len({cards[k]["atlas_id"] for k in members}), 58)
        for k, card in cards.items():
            self.assertEqual(card["url"], "https://transphoto.org/photo/" + k[1:] + "/")
            self.assertTrue(card["source_date"] and card["evidence"])
            self.assertEqual(k in members, card["status"] == "pastvu")
            if card["status"] == "catalog":
                self.assertEqual(atlas_by_member[pubs[k]], card["atlas_id"])
            if card["status"] == "unplaced":
                self.assertFalse(any(card[x] for x in ("atlas_id", "source_lat", "source_lon", "source_dir")))
        for r in pairs:
            k, p = r["publication_id"], r["pastvu_id"]
            self.assertEqual(r["url"], cards[k]["url"])
            self.assertEqual(r["pastvu_url"], "https://pastvu.com/p/" + p[1:])
            self.assertIn((k, r["pastvu_url"]), reviewed)
            self.assertEqual(atlas_by_member[p], cards[k]["atlas_id"])
            self.assertGreaterEqual(int(r["sift_inliers"]), 85)
            self.assertTrue(5 <= int(r["tiles"]) <= 9)
        self.assertEqual(cards["T543282"]["atlas_id"], cards["T1895328"]["atlas_id"])

    def test_postwar_tram(self):
        rows = read_csv("methods/tram/postwar/cards.csv")
        pairs = read_csv("methods/tram/postwar/matches.csv")
        cards = {r["publication_id"]: r for r in rows}
        self.assertEqual(len(cards), len(rows))
        self.assertEqual(Counter(r["status"] for r in rows),
                         {"pastvu": 71, "catalog": 7, "unplaced": 5, "film": 1})
        self.assertFalse(set(cards) & {"T" + r["transphoto_id"]
                                      for r in read_csv("methods/tram/seventies/cards.csv")})
        self.assertEqual(Counter(r["relation"] for r in pairs),
                         {"same": 71, "different": 1, "composite": 1, "panel": 2})
        self.assertEqual(len({(r["publication_id"], r["pastvu_id"]) for r in pairs}), 75)
        atlas_by_member = {m: r["id"] for r in read_csv("atlas.csv") for m in r["member_ids"].split()}
        pubs = {r["publication_id"]: r["photo_id"] for r in read_csv("publications.csv")}
        reviewed = {(r["external_id"], r["pastvu"]) for r in read_csv("overlap.csv")
                    if r["check"] == "reviewed"}
        matched = [r for r in pairs if r["relation"] in ("same", "composite")]
        self.assertEqual(len({r["pastvu_id"] for r in matched}), 71)
        self.assertEqual(len({atlas_by_member[r["pastvu_id"]] for r in matched}), 70)
        self.assertEqual({r["publication_id"] for r in matched},
                         {k for k, card in cards.items() if card["status"] == "pastvu"})
        for k, card in cards.items():
            self.assertEqual(card["url"], "https://transphoto.org/photo/" + k[1:] + "/")
            self.assertTrue(card["source_date"] and card["evidence"])
            if card["status"] == "catalog":
                self.assertEqual(atlas_by_member[pubs[k]], card["atlas_id"])
            if card["status"] in ("unplaced", "film"):
                self.assertFalse(any(card[x] for x in ("atlas_id", "source_lat", "source_lon", "source_dir")))
        for r in pairs:
            k, p = r["publication_id"], r["pastvu_id"]
            self.assertEqual(r["url"], cards[k]["url"])
            self.assertEqual(r["pastvu_url"], "https://pastvu.com/p/" + p[1:])
            self.assertEqual((k, r["pastvu_url"]) in reviewed, r in matched)
            if r in matched:
                self.assertEqual(atlas_by_member[p], cards[k]["atlas_id"])
            self.assertTrue(r["evidence"] and int(r["sift_inliers"]) > 0)
        self.assertNotEqual(cards["T406580"]["atlas_id"], cards["T1846401"]["atlas_id"])
        self.assertEqual(cards["T2239484"]["atlas_id"], "P707028")
        self.assertEqual(pubs["O851481084440"], "T1846080")

    def test_dorokhov(self):
        rows = read_csv("methods/tram/dorokhov.csv")
        series = museum_items("22564")
        self.assertEqual(len(rows), len(series))
        pv = {r["cid"]: r["url"] for r in read_csv("pastvu.csv")}
        for n, (r, obj) in enumerate(zip(rows, series), 1):
            self.assertEqual((r["inventory"], r["url"], r["inventory_code"]),
                             (obj["inventory"], obj["url"], obj["inventory_code"]))
            self.assertEqual(r["group"] == "album", n >= 10)
            self.assertEqual(r["assessment"] == "unresolved", not obj["lat"])
            self.assertEqual(r["comparison_urls"].split(), [pv[p] for p in r["pastvu_ids"].split()])
        self.assertEqual(series[14]["catalog_ids"], "O869146760217")
        self.assertEqual(rows[26]["pastvu_ids"], "175234")
        self.assertEqual(rows[41]["pastvu_ids"], "175232")
        self.assertEqual(sum(map(museum_review, series)), 35)

    def test_indirect_museum_credits(self):
        items = {r["catalog_id"]: r for r in read_csv("museum-index.csv")}
        pairs = {(r["external_id"], r["url"], r["pastvu"])
                 for r in read_csv("overlap.csv") if r["check"] == "reviewed"}
        links = read_csv("museum-matches.csv")
        keys = {(r["catalog_id"], r["publication_id"], r["pastvu_id"]) for r in links}
        self.assertEqual(len(keys), len(links))
        self.assertIn(("10257953", "T1216607", "1068083"), keys)
        self.assertIn(("10257953", "T1216607", "2374188"), keys)
        self.assertIn(("5996837", "T1669803", "1664028"), keys)
        self.assertIn(("11217855", "C87083372", "1102868"), keys)
        self.assertFalse(items["11217855"]["cited_by_pastvu"])
        self.assertIn("carriages", items["22021987"]["topic"])
        self.assertIn("dog", items["22021969"]["topic"])
        for link in links:
            obj = items[link["catalog_id"]]
            self.assertEqual(link["url"], obj["url"])
            self.assertEqual(link["pastvu_url"], "https://pastvu.com/p/" + link["pastvu_id"])
            self.assertIn((link["publication_id"], link["publication_url"], link["pastvu_url"]), pairs)
            self.assertIn(link["publication_url"], obj["bibliography"].split())
            self.assertTrue(link["evidence"].strip())
            self.assertFalse(museum_review(obj))
        self.assertFalse(items["10257953"]["cited_by_pastvu"])
        self.assertFalse(items["5996837"]["cited_by_pastvu"])
        self.assertEqual(museum_items("27141/43")[0]["location_status"], "street_only")
        self.assertTrue(museum_review(museum_items("22564/4")[0]))

    def test_museum_sites(self):
        rows = read_csv("museum-index.csv")
        keys = {r["series"] + "/" + r["item"]: r for r in rows}
        self.assertEqual(len(rows), len(keys))
        self.assertEqual(len(rows), len({r["catalog_id"] for r in rows}))
        self.assertEqual(sum(bool(r["cited_by_pastvu"]) for r in rows), 132)
        self.assertEqual(sum(bool(r["mentioned_by_pastvu"]) for r in rows), 40)
        for key, r in keys.items():
            self.assertTrue(r["url"].endswith("?id=" + r["catalog_id"]))
            self.assertEqual(bool(r["lat"]), r["location_status"] == "scene")
            self.assertEqual(bool(r["lat"]), bool(r["lon"]))
            if r["lat"]:
                self.assertTrue(inside(float(r["lon"]), float(r["lat"])))
                self.assertTrue(r["location_sources"] and r["location_basis"] and r["place"])
            for other in r["related_items"].split():
                self.assertNotEqual(other, key)
                self.assertIn(key, keys[other]["related_items"].split())

    def test_roundtrip(self):
        rows = list(inventory(*check()))
        result = search(rows, "W244798", (54.788536, 32.053498, 1), (1941, 1941))
        self.assertIn("W244798", [p["id"] for _, p in result])
        with tempfile.TemporaryDirectory() as tmp:
            export(rows, tmp)
            data = json.loads((Path(tmp) / "cameras.geojson").read_text("utf-8"))
            self.assertEqual(len(data["features"]), len(rows))
            point = next(x for x in data["features"] if x["id"] == "W244798")
            self.assertEqual(point["geometry"]["coordinates"], [32.053498, 54.788536])
            self.assertEqual(point["properties"]["radius_band_m"], 10)
            with (Path(tmp) / "catalog.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(len(list(csv.DictReader(f))), len(rows))


if __name__ == "__main__":
    unittest.main()

