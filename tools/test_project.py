"""Run with python3 tools/test_project.py. No API and no image files."""
import csv
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from check import ROOT, check, unique, validate
from catalog import inventory, search, export, streets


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
                         ("year_from", 1950), ("radius_m", 10.1), ("radius_m", False),
                         ("azimuth", 360), ("azimuth", -1), ("lon", float("nan")),
                         ("location_class", "C"), ("interior", "true")):
            with self.subTest(field=k), self.assertRaises(ValueError):
                data = deepcopy(self.photo)
                data["photos"][0][k] = value
                validate(data, data["issue"], set(), set())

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
            with (Path(tmp) / "catalog.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(len(list(csv.DictReader(f))), len(rows))


if __name__ == "__main__":
    unittest.main()

