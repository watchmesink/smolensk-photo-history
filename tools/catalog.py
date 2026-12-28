"""Search the seed and accepted submissions, or export CSV and GeoJSON without network access."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

from check import ROOT, check, read_csv


def inventory(base, reports):
    for p in base:
        yield dict(id=p["ID"], title=p["Кадр"], year_from=int(p["С года"]),
                   year_to=int(p["По год"]), dating=p["Основание датировки"],
                   url=p["Ссылка"], locator=p["Где искать"], place=p["Место съёмки"],
                   lat=float(p["Широта"]), lon=float(p["Долгота"]),
                   azimuth=int(p["Азимут от севера, °"]), location_class=p["Привязка"],
                   radius_m=None, interior=p["Интерьер"] == "да",
                   evidence=p["Где стоял фотограф"],
                   controls=(p["Контрольные виды"] + " " + p["Опорные объекты OSM"]).split(),
                   comparison=p["Сверка с PastVu"], issue=None, owner=None)
    for r in reports:
        for p in r["photos"]:
            yield dict(p, issue=r["issue"], owner=r["owner"])


def feature(p):
    props = {k: v for k, v in p.items() if k not in ("lat", "lon")}
    return dict(type="Feature", id=p["id"], properties=props,
                geometry=dict(type="Point", coordinates=[p["lon"], p["lat"]]))


def distance(p, lat, lon):
    return math.hypot((p["lat"] - lat) * 111320, (p["lon"] - lon) * 64328)


def normalized(text):
    return text.casefold().replace("ё", "е")


def search(rows, query="", near=None, years=None):
    aliases = defaultdict(list)
    for s in read_csv("publications.csv"):
        aliases[s["ID кадра"]].append(" ".join((s["Ссылка"], s["Источник"],
                                               s["Где искать"], s["ID публикации"])))
    found = []
    for p in rows:
        if years and (p["year_from"] > years[1] or p["year_to"] < years[0]):
            continue
        d = distance(p, *near[:2]) if near else 0
        if near and d > near[2]:
            continue
        if query:
            body = normalized(" ".join([str(val) for val in p.values()] + aliases[p["id"]]))
            if not all(token in body for token in normalized(query).split()):
                continue
        found.append((d, p))
    return sorted(found, key=lambda x: (x[0], x[1]["year_from"], x[1]["id"]))


def export(rows, folder):
    folder = Path(folder)
    folder.mkdir(exist_ok=True, parents=True)
    collection = dict(type="FeatureCollection",
                      attribution="© OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright",
                      features=[feature(p) for p in rows])
    with (folder / "cameras.geojson").open("w", encoding="utf-8") as f:
        json.dump(collection, f, ensure_ascii=False, allow_nan=False)
    with (folder / "catalog.csv").open("w", encoding="utf-8-sig", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]))
        out.writeheader()
        for p in rows:
            out.writerow(dict(p, controls=" ".join(p["controls"])))


def main():
    parser = argparse.ArgumentParser(description="Смоленск. Поиск и сборка локального каталога.")
    parser.add_argument("query", nargs="?", default="", help="название, ID или URL")
    parser.add_argument("--near", nargs=3, type=float, metavar=("ШИРОТА", "ДОЛГОТА", "МЕТРЫ"))
    parser.add_argument("--years", nargs=2, type=int, metavar=("ОТ", "ДО"))
    parser.add_argument("--export", action="store_true", help="весь каталог в dist/")
    args = parser.parse_args()
    rows = list(inventory(*check()))
    if args.export:
        if args.query or args.near or args.years:
            parser.error("--export выполняется отдельно, без фильтров")
        export(rows, ROOT / "dist")
        print(len(rows), "точек · dist/catalog.csv · dist/cameras.geojson")
        return
    if args.years and args.years[0] > args.years[1]:
        parser.error("перепутаны годы")
    if args.near and (any(not math.isfinite(x) for x in args.near) or args.near[2] <= 0):
        parser.error("проверьте координаты и радиус")
    result = search(rows, args.query, args.near, args.years)
    for d, p in result:
        print(p["id"], f'{d:.0f} м' if args.near else "", p["year_from"], p["year_to"],
              p["title"], f'{p["lat"]}, {p["lon"]}', str(p["azimuth"]) + "°", p["url"])
    print("Кадров", len(result))


if __name__ == "__main__":
    main()

