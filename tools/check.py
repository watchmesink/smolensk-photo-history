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
    need(type(obj) is dict, "ожидался объект JSON")
    diff = set(names.split()) ^ set(obj)
    need(not diff, "отсутствуют или лишние поля " + ", ".join(sorted(diff)))


def wording(value):
    need(isinstance(value, str) and value.strip(), "нужен непустой текст")
    need(not re.search(r"^\s*[=+@]|/Users/|data:image/|file://|BEGIN .*PRIVATE KEY", value, re.I),
         "проверьте текст на локальные пути, формулы и приватные данные")


def link(url):
    wording(url)
    u = urlsplit(url)
    need(u.scheme in {"http", "https"} and u.hostname and "." in u.hostname
         and not u.username and not u.password and not re.search(r"\s", url),
         "нужна публичная ссылка на источник")
    need(not set(k.lower() for k in parse_qs(u.query)) &
         {"token", "key", "sig", "auth", "password", "session", "access_token"},
         "замените ссылку с ключом постоянной ссылкой на публичный источник")


def inside(x, y):
    def in_ring(ring):
        return sum((b > y) != (d > y) and x < a + (y-b)*(c-a)/(d-b)
                   for (a, b), (c, d) in zip(ring, ring[1:])) % 2
    return in_ring(BORDER[0]) and not any(in_ring(r) for r in BORDER[1:])


def validate(r, number, ids, sources):
    fields(r, REPORT)
    need(type(r["issue"]) is int and r["issue"] == number > 0, "не совпадает номер задачи")
    for k in ("owner", "scope", "findings"):
        wording(r[k])
    need(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,38}", r["owner"]), "нужен логин GitHub")
    need(type(r["checked"]) is list and r["checked"], "нет проверенных источников")
    for c in r["checked"]:
        fields(c, "url result")
        link(c["url"])
        wording(c["result"])
    need(type(r["photos"]) is list, "photos должен быть массивом")
    for p in r["photos"]:
        fields(p, PHOTO)
        for k in "id title dating locator place evidence comparison".split():
            wording(p[k])
        key = p["id"]
        need(re.fullmatch(f"s{number}-[0-9]{{2,}}", key) and key not in ids, "проверьте ID " + key)
        ids.add(key)
        link(p["url"])
        host = urlsplit(p["url"]).hostname.lower()
        need(host != "pastvu.com" and not host.endswith(".pastvu.com"), "PastVu служит для сверки")
        src = (p["url"], p["locator"].strip().casefold())
        need(src not in sources, "такая публикация с этим указателем уже учтена")
        sources.add(src)
        need(type(p["year_from"]) is int and type(p["year_to"]) is int and
             1800 <= p["year_from"] <= p["year_to"] < 1970, "проверьте годы съёмки")
        for k in ("lat", "lon", "radius_m", "azimuth"):
            need(type(p[k]) in (int, float) and math.isfinite(p[k]), "нужно число в " + k)
        need(inside(p["lon"], p["lat"]), "точка вне границ Смоленска")
        need(0 <= p["azimuth"] < 360, "азимут от 0 до 360 без 360")
        need(0 < p["radius_m"] <= 10, "положение камеры недостаточно точно для photos")
        need(p["location_class"] in ("A", "B") and type(p["interior"]) is bool, "класс или интерьер")
        need(type(p["controls"]) is list, "нужны ссылки на ориентиры")
        for url in p["controls"]:
            link(url)
        need(len(set(p["controls"]) - {p["url"]}) >= 2, "укажите две разные контрольные ссылки")


def read_csv(name):
    with (ROOT / "base" / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def unique(pairs):
    obj = dict(pairs)
    need(len(pairs) == len(obj), "повторяющиеся поля JSON")
    return obj


def check():
    rows = read_csv("photos.csv")
    ids = {x["ID"] for x in rows}
    need(len(rows) == len(ids) and all(ids), "повтор ID в базовом срезе")
    publications = read_csv("publications.csv")
    grouped = {}
    for item in publications:
        key = item["ID кадра"]
        need(key in ids, "публикация с неизвестным ID " + key)
        grouped.setdefault(key, []).append(item)
    for x in rows:
        pubs = grouped.get(x["ID"], [])
        need(len(pubs) == int(x["Публикаций"]) and sum(s["Основная"] == "да" for s in pubs) == 1,
             "расхождение с публикациями " + x["ID"])
        need(1800 <= int(x["С года"]) <= int(x["По год"]) < 1970, "неверный год " + x["ID"])
        need(0 <= int(x["Азимут от севера, °"]) < 360, "неверный азимут " + x["ID"])
        need(inside(float(x["Долгота"]), float(x["Широта"])), "вне города " + x["ID"])
    sources = {(x["Ссылка"], x["Где искать"].strip().casefold())
               for x in publications}
    reports = []
    for path in sorted(FOLDER.iterdir()):
        if path.name in ("README.md", ".DS_Store"):
            continue
        try:
            need(path.is_file() and not path.is_symlink() and re.fullmatch(r"[1-9][0-9]*\.json", path.name),
                 "разрешены только файлы <номер>.json")
            report = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
            validate(report, int(path.stem), ids, sources)
            reports.append(report)
        except (ValueError, TypeError, OSError) as exc:
            raise ValueError(path.name + " — " + str(exc)) from exc
    return rows, reports


if __name__ == "__main__":
    try:
        base, entries = check()
    except (ValueError, TypeError, OSError) as exc:
        sys.exit("Ошибка — " + str(exc))
    print("OK. Базовых кадров", len(base), "· отчётов", len(entries),
          "· новых кадров", sum(len(r["photos"]) for r in entries))

