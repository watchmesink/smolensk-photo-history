"""Validate research contributions offline with the Python standard library."""
import csv
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "contributions"
BORDER = json.loads((ROOT / "base/city.geojson").read_text("utf-8"))["geometry"]["coordinates"]
REPORT = "issue owner scope checked findings photos"
PHOTO = ("id title year_from year_to dating url locator place lat lon azimuth "
         "location_class radius_m interior evidence controls comparison")


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def fields(obj, names):
    need(type(obj) is dict, "Expected a JSON object")
    diff = set(names.split()) ^ set(obj)
    need(not diff, "Missing or unexpected fields — " + ", ".join(sorted(diff)))


def wording(value):
    need(isinstance(value, str) and value.strip(), "Expected nonempty text")
    need(not re.search(r"^\s*[=+@]|/Users/|data:image/|file://|BEGIN .*PRIVATE KEY", value, re.I),
         "Remove local paths, spreadsheet formulas and private data")


def link(url):
    wording(url)
    u = urlsplit(url)
    need(u.scheme in {"http", "https"} and u.hostname and "." in u.hostname
         and not u.username and not u.password and not re.search(r"\s", url),
         "Expected a public source URL")
    need(not set(k.lower() for k in parse_qs(u.query)) &
         {"token", "key", "sig", "auth", "password", "session", "access_token"},
         "Replace URL with a stable public link without access keys")


def inside(x, y):
    def in_ring(ring):
        return sum((b > y) != (d > y) and x < a + (y-b)*(c-a)/(d-b)
                   for (a, b), (c, d) in zip(ring, ring[1:])) % 2
    return in_ring(BORDER[0]) and not any(in_ring(r) for r in BORDER[1:])


def validate(r, number, ids, sources):
    fields(r, REPORT)
    need(type(r["issue"]) is int and r["issue"] == number > 0, "Issue number must match the filename")
    for k in ("owner", "scope", "findings"):
        wording(r[k])
    need(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}", r["owner"]), "Enter a GitHub username without @")
    need(type(r["checked"]) is list and r["checked"], "List the sources you checked")
    for c in r["checked"]:
        fields(c, "url result")
        link(c["url"])
        wording(c["result"])
    need(type(r["photos"]) is list, "photos must be an array")
    for p in r["photos"]:
        fields(p, PHOTO + (" aerial" if isinstance(p, dict) and "aerial" in p else ""))
        need(type(p.get("aerial", False)) is bool and not (p.get("aerial") and p["interior"]),
             "Aerial must be a boolean. Mark only one of aerial or interior as true")
        for k in "id title dating locator place evidence comparison".split():
            wording(p[k])
        key = p["id"]
        need(re.fullmatch(rf"s{number}-(?:[a-z0-9]+-)*[0-9]{{2,}}", key) and key not in ids,
             "Check ID " + key)
        ids.add(key)
        link(p["url"])
        host = urlsplit(p["url"]).hostname.lower()
        need(host != "pastvu.com" and not host.endswith(".pastvu.com"), "Use PastVu only as a comparison source")
        src = (p["url"], p["locator"].strip().casefold())
        need(src not in sources, "This publication and locator are already in the catalog")
        sources.add(src)
        need(type(p["year_from"]) is int and type(p["year_to"]) is int and
             1800 <= p["year_from"] <= p["year_to"] < 1980, "Check exposure years")
        for k in ("lat", "lon", "radius_m", "azimuth"):
            if k in ("radius_m", "azimuth") and p[k] is None:
                continue
            need(type(p[k]) in (int, float) and math.isfinite(p[k]), "Expected a finite number in " + k)
        need(inside(p["lon"], p["lat"]), "The pin is outside Smolensk")
        need(p["azimuth"] is None or 0 <= p["azimuth"] < 360, "Check the bearing or use null")
        need(p["radius_m"] is None or p["radius_m"] > 0, "Enter a positive radius or null")
        need(p["location_class"] in ("A", "B", "C") and type(p["interior"]) is bool,
             "Check location_class and interior")
        if p["location_class"] == "C":
            need(p["radius_m"] is None and p["azimuth"] is None,
                 "Use null for both camera fields on a scene pin")
        need(type(p["controls"]) is list, "Provide an array of control URLs")
        for url in p["controls"]:
            link(url)
        need(set(p["controls"]) - {p["url"]}, "Give at least one separate reference or map URL")


def read_csv(name):
    with (ROOT / "base" / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def unique(pairs):
    obj = dict(pairs)
    need(len(pairs) == len(obj), "Duplicate JSON keys")
    return obj


def check():
    rows = read_csv("photos.csv")
    ids = {x["id"] for x in rows}
    need(len(rows) == len(ids) and all(ids), "Duplicate or empty ID in seed")
    publications = read_csv("publications.csv")
    grouped = {}
    for item in publications:
        key = item["photo_id"]
        need(key in ids, "Publication points to unknown ID " + key)
        grouped.setdefault(key, []).append(item)
    for x in rows:
        need(x["location_class"] in ("A", "B", "C"), "Check location class for " + x["id"])
        need(x["aerial"] in ("true", "false") and x["interior"] in ("true", "false")
             and not (x["aerial"] == x["interior"] == "true"), "Invalid view type for " + x["id"])
        scene = x["location_class"] == "C"
        need(x["pin_type"] == ("scene" if scene else "camera"), "Invalid pin type for " + x["id"])
        need(not scene or not (x["azimuth"] or x["radius_band_m"]), "Camera data on a scene pin")
        need(not x["radius_band_m"] or int(x["radius_band_m"]) > 0,
             "Invalid camera radius band for " + x["id"])
        pubs = grouped.get(x["id"], [])
        need(all(p["radius_band_m"] == x["radius_band_m"] and p["pin_type"] == x["pin_type"]
                 and p["azimuth"] == x["azimuth"] for p in pubs),
             "Inconsistent radius bands for " + x["id"])
        need(len(pubs) == int(x["publication_count"]) and sum(s["primary"] == "true" for s in pubs) == 1,
             "Publication count or primary record mismatch for " + x["id"])
        need(1800 <= int(x["year_from"]) <= int(x["year_to"]) < 1980, "Invalid year for " + x["id"])
        need(not x["azimuth"] or 0 <= int(x["azimuth"]) < 360, "Invalid bearing for " + x["id"])
        need(inside(float(x["lon"]), float(x["lat"])), "Outside the city boundary — " + x["id"])
    sources = {(x["url"], x["locator"].strip().casefold())
               for x in publications}
    reports = []
    for path in sorted(FOLDER.iterdir()):
        if path.name in ("README.md", ".DS_Store"):
            continue
        try:
            need(path.is_file() and not path.is_symlink() and
                 re.fullmatch(r"[1-9][0-9]*(?:-[a-z0-9]+)*\.json", path.name),
                 "Use a name like 4-press-house.json")
            report = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
            validate(report, int(path.stem.split("-")[0]), ids, sources)
            reports.append(report)
        except (ValueError, TypeError, OSError) as exc:
            raise ValueError(path.name + " — " + str(exc)) from exc
    return rows, reports


if __name__ == "__main__":
    try:
        base, entries = check()
    except (ValueError, TypeError, OSError) as exc:
        sys.exit("Error — " + str(exc))
    print("OK. Seed exposures", len(base), "· reports", len(entries),
          "· new exposures", sum(len(r["photos"]) for r in entries))

