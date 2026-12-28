"""Run with python3 tools/test_project.py. No API and no image files."""
import csv
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from check import ROOT, check, unique, validate
from catalog import inventory, search, export, streets, album_topics


def example(name):
    return json.loads((ROOT / "examples" / (name + ".json")).read_text("utf-8"))


class TestCatalog(unittest.TestCase):
    def setUp(self):
        self.photo = example("photo")
        self.report = example("report")

    def test_examples(self):
        validate(self.photo, 99999, set(), set())
        validate(self.report, 99998, set(), set())

    def test_numeric_fields(self):
        for k, value in (("lat", 54.0), ("lat", 32.05), ("year_to", 1970),
                         ("year_from", 1950), ("radius_m", 20.1), ("radius_m", 0),
                         ("radius_m", -1), ("radius_m", False), ("radius_m", float("inf")),
                         ("azimuth", 360), ("azimuth", -1), ("lon", float("nan")),
                         ("location_class", "C"), ("interior", "true")):
            with self.subTest(field=k), self.assertRaises(ValueError):
                data = deepcopy(self.photo)
                data["photos"][0][k] = value
                validate(data, data["issue"], set(), set())

    def test_radius_bands(self):
        for value, expected in ((4.5, 10), (10, 10), (10.01, 20), (17, 20), (20, 20)):
            with self.subTest(radius=value):
                data = deepcopy(self.photo)
                data["photos"][0]["radius_m"] = value
                validate(data, data["issue"], set(), set())
                record, = inventory([], [data])
                self.assertEqual(record["radius_band_m"], expected)
                self.assertEqual(record["radius_m"], value)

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
            for b in ("10", "20"):
                self.assertEqual(sum(p["radius_band_m"] == b for p in rows),
                                 int(t["band_" + b + "m"]))

    def test_fields(self):
        for k, value in (("url", "file:///test"), ("controls", []),
                         ("controls", ["https://example.org"] * 2),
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
        for term in ("12862/1", "som 12862/1", "СОМ 12863/1", "Press House", "6609965"):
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

