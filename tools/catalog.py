"""Search the Smolensk catalog or export selected records offline."""
import argparse
import csv
from functools import lru_cache
import json
import math
import re
from collections import defaultdict
from pathlib import Path

from atlas import ATTRIBUTION, collect
from check import ROOT, check, read_csv


def radius_band(value):
    """Report a conservative radius band without imposing a maximum."""
    if value is None:
        return None
    return next((b for b in (10, 20, 50, 100, 250, 500, 1000) if value <= b),
                math.ceil(value))


def period_of(p):
    if p["year_to"] < 1941:
        return "prewar"
    if 1941 <= p["year_from"] and p["year_to"] <= 1945:
        return "wartime"
    if p["year_from"] >= 1946:
        return "postwar"
    return "mixed"


def inventory(base, reports):
    for p in base:
        yield dict(id=p["id"], title=p["title"], year_from=int(p["year_from"]),
                   year_to=int(p["year_to"]), dating=p["dating"],
                   url=p["url"], locator=p["locator"], place=p["place"],
                   lat=float(p["lat"]), lon=float(p["lon"]),
                   azimuth=int(p["azimuth"]) if p["azimuth"] else None,
                   location_class=p["location_class"], pin_type=p["pin_type"],
                   radius_m=None, radius_band_m=int(p["radius_band_m"]) if p["radius_band_m"] else None,
                   interior=p["interior"] == "true", aerial=p["aerial"] == "true",
                   evidence=p["evidence"],
                   controls=(p["comparison_urls"] + " " + p["osm_references"]).split(),
                   comparison=p["comparison"], issue=None, owner=None)
    for r in reports:
        for p in r["photos"]:
            yield dict(p, aerial=p.get("aerial", False), radius_band_m=radius_band(p["radius_m"]),
                       pin_type="scene" if p["location_class"] == "C" else "camera",
                       issue=r["issue"], owner=r["owner"])


def feature(p):
    props = {k: v for k, v in p.items() if k not in ("lat", "lon")}
    geometry = None if p["lat"] is None else dict(type="Point", coordinates=[p["lon"], p["lat"]])
    return dict(type="Feature", id=p["id"], properties=props, geometry=geometry)


def distance(p, lat, lon):
    return math.hypot((p["lat"] - lat) * 111320, (p["lon"] - lon) * 64328)


def normalized(text):
    return text.casefold().replace("ё", "е")


def matches_term(term, text):
    """Keep partial text matches, but require complete PastVu IDs and page URLs."""
    if term not in text:
        return False
    if re.fullmatch(r"(?:p|https://pastvu\.com/p/)[0-9]+", term):
        return re.search(r"\b" + re.escape(term) + r"\b", text) is not None
    return True


def street_key(text):
    """Fold German variants and provide a simple Latin lookup of Cyrillic place names."""
    text = normalized(text).replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
    table = dict(zip("абвгдежзийклмнопрстуфхцчшщыэюя",
                     "a b v g d e zh z i y k l m n o p r s t u f kh ts ch sh shch y e yu ya".split()))
    return "".join(table.get(c, c) for c in text if c.isalnum() and c not in "ъь")


def streets(query):
    tokens = [k for k in map(street_key, query.split()) if k]
    if not tokens:
        return []
    matches = []
    for r in read_csv("streets-1941.csv"):
        terms = [street_key(r[key]) for key in ("old_name_original", "ordered_name_original",
                                                "german_in_cyrillic", "german_search_hint", "district")]
        if all(any(token in term for term in terms) for token in tokens):
            matches.append(r)
    return matches


def print_streets(query):
    items = streets(query)
    for r in items:
        print(f'{r["row"]} · {r["section"]} {r["district"]} · '
              f'{r["old_name_original"]} → {r["ordered_name_original"]} · '
              f'{r["german_in_cyrillic"]} · search hint {r["german_search_hint"]}')
    unit = "row" if len(items) == 1 else "rows"
    print(f"{len(items)} {unit} · GASO Р-2573/1/1, leaf 43, order 44 of 13 December 1941")
    if items:
        print("German search hints are reconstructions. A question mark flags an uncertain reading.")
        print("https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf")


def album_topics(query):
    """Match the two museum albums by topic, museum code, or catalog URL."""
    query = " ".join(normalized(query).replace("сом ", "som ").split())
    if not query:
        return []
    query = re.sub(r"(?<=/) +(?=\d)", "", query)
    prints = defaultdict(list)
    for record in read_csv("methods/construction/prints.csv"):
        prints[record["topic"]].append(record)
    reprints = defaultdict(list)
    for pair in read_csv("methods/construction/comparisons.csv"):
        reprints[pair["topic"]].append(pair)
    entries = []
    for row in read_csv("construction-index.csv"):
        values = [normalized(v).replace("сом ", "som ") for v in row.values()]
        row["prints"] = prints[row["som_12863"]]
        row["reprints"] = reprints[row["som_12863"]]
        for record in row["prints"]:
            values.extend(normalized(record[x]) for x in ("caption", "register_number"))
        for pair in row["reprints"]:
            values.extend(normalized(pair[x]) for x in ("reference", "copy", "copy_url"))
        codes = [normalized(row["som_" + x]).replace("сом ", "") for x in ("12862", "12863")]
        if query.removeprefix("som ").startswith(("12862/", "12863/")):
            matches = query.removeprefix("som ") in codes
        else:
            matches = all(any(matches_term(t, value) for value in values) for t in query.split())
        if matches:
            entries.append(row)
    return entries


def print_topics(query):
    rows = album_topics(query)
    for row in rows:
        print(row["subject"], "·", row["relationship"])
        for item in row["prints"]:
            print(" ", item["inventory"], "·", item["register_number"], item["source"])
            print("  ", item["finish"], item["dimensions"], "·", item["caption"])
        for pair in row["reprints"]:
            where = " item " + pair["position"] if pair["position"] else ""
            print(" ", pair["reference"], "=", pair["copy"] + where, pair["copy_url"])
            if not row["compare_pastvu"] and pair is row["reprints"][0]:
                print("  ", pair["reference"], pair["reference_url"])
        for key, label in (("identified_as_design", "Design"),
                           ("compare_pastvu", "Compare"),
                           ("entry_linked_from_pastvu", "Cited by PastVu"),
                           ("parallel_ok_publication", "Same view as PastVu"),
                           ("note", "Note")):
            if row[key]:
                print(" ", label, "·", row[key])
    print("Topics", len(rows), "· A shared subject alone cannot establish a shared exposure.")


def museum_items(query):
    """Match museum series, exact inventory numbers, inclusive ranges or search terms."""
    q = normalized(" ".join(query.split()))
    if not q:
        return []
    q = re.sub(r"^(?:(?:smz kp|смз кп|som|сом) |(?:гнима (?:нф[ -])?оф|gnima (?:nf[ -])?of)[ -])", "", q)
    q = re.sub(r"^(?:км\s*оф|km\s*of)\s*[-– ]\s*(?=\d)", "", q)
    q = re.sub(r"^(?:кгом|kgom)\s*1\s*[-– ]\s*(?=\d)", "", q)
    q = re.sub(r"^(?:(?:гцмсир|gtsmsir)(?:\s+(?:гик|gik))?|гим|gim)\s+(?=\d)", "", q)
    q = re.sub(r"^(?:дмц\s*кп|dmts\s*kp)\s*[-– ]\s*(?=\d)", "", q)
    q = re.sub(r"^(?:гми спб|gmi spb)\s+(?=(?:363242|312500)(?:\s*/|$))", "", q)
    q = re.sub(r"^(?:ммг\s*к|mmg\s*k|ромк\s*кп|romk\s*kp|кхим|kkhim|вкм|vkm|гиммз\s*кп|gimmz\s*kp)\s*[-– ]\s*(?=\d)", "", q)
    # Torzhok and Maloyaroslavets assign a separate inventory number to each card.
    q = re.sub(r"^(?:ммкп|mmkp)(?=\s|[-–/]|$)", "MMKP", q)
    q = re.sub(r"^(?:виэм(?:\s*кп)?|viem(?:\s*kp)?)(?=\s|[-–/]|$)", "VIEM", q)
    # St Petersburg registers each print separately. XII is the inventory section.
    q = re.sub(r"^(?:(?:гми спб|gmi spb)\s+(?:инв\.\s*№\s*[-–]?\s*)?)?xii(?=\s*[-–/]|$)", "XII", q)
    code = re.fullmatch(r"(XII)(?:\s*[-–/]\s*(\d+)(?:\s*[-–]\s*(\d+))?\s*ф?)?", q)
    if not code:
        code = re.fullmatch(r"(MMKP|VIEM)(?:\s*[-–/ ]\s*(\d+)(?:\s*[-–]\s*(\d+))?)?", q)
    if not code:
        code = re.fullmatch(r"(\d+)(?:\s*/\s*(\d+[а-я]?)(?:\s*[-–]\s*(\d+[а-я]?|[а-я]))?)?", q)
    rows = read_csv("museum-index.csv")
    if q == "*":
        return rows
    if code and (code.group(2) or code.group(1) in {r["series"] for r in rows}):
        series, start, end = code.groups()
        subset = [r for r in rows if r["series"] == series]
        if not start:
            return subset
        # A numeric parent includes its lettered prints. Keep /170а and /170д distinct.
        def part(value):
            m = re.fullmatch(r"(\d+)([а-я]?)", value.casefold())
            return int(m[1]), m[2]

        low = part(start)
        if end and end.isalpha():
            end = str(low[0]) + end
        number, suffix = part(end or start)
        high = (number, suffix or "\uffff")
        return [r for r in subset if low <= part(r["item"]) <= high]
    if code:
        return [r for r in rows if q in (r["catalog_id"], r["register_id"])]
    q = normalized(q)
    if re.fullmatch(r"p\d+", q):
        page = "https://pastvu.com/p/" + q[1:]
        return [r for r in rows if any(page in r[f].split() for f in
                ("cited_by_pastvu", "mentioned_by_pastvu", "compare_pastvu"))]
    # Resolve exact inventory codes separately from the museum's main register.
    q = re.sub(r"^fn(?=[ –-]\s*\d)", "фн", q)
    for prefix in (r"фн\s*[-– ]\s*", r"ф\s*/\s*"):
        photo_code = re.fullmatch(prefix + r"(\d+)(?:\s*[-–]\s*(\d+))?", q)
        if not photo_code:
            continue
        first, last = photo_code.groups()
        matches = []
        for r in rows:
            field = re.fullmatch(prefix + r"(\d+)", normalized(r["inventory_code"]))
            if field and int(first) <= int(field[1]) <= int(last or first):
                matches.append((int(field[1]), r))
        return [r for _, r in sorted(matches, key=lambda pair: pair[0])]
    for alias, original in (("arkashev", "аркашев"), ("dorokhov", "дорохов"), ("savin", "савин"),
                            ("germany", "германия"), ("collotype", "фототипия"),
                            ("klepikov", "клепиков"), ("kletnova", "клетнова"),
                            ("shimansky", "шиманский"), ("kaverznev", "каверзнев")):
        q = re.sub(r"\b" + alias + r"\b", original, q)
    result = []
    for row in rows:
        terms = normalized(" ".join([row[k] for k in (
            "series", "inventory", "topic", "place", "place_original", "title_original",
            "author_original", "date_original", "location_status", "check_edition", "url",
            "inventory_code", "production_place_original", "technique_original", "dimensions_original",
            "cited_by_pastvu", "mentioned_by_pastvu", "compare_pastvu", "related_items", "note",
            "catalog_ids", "bibliography", "location_basis", "description_role")]))
        if all(matches_term(t, terms) for t in q.split()):
            result.append(row)
    return result


@lru_cache(maxsize=1)
def museum_matches():
    """Group reviewed copies that explicitly credit a museum item."""
    links = defaultdict(list)
    for r in read_csv("museum-matches.csv"):
        links[r["catalog_id"]].append(r)
    return dict(links)


def museum_review(row):
    """Keep placeable leads without a publication credit in either collection."""
    return bool(row["lat"] and not row["cited_by_pastvu"] and not row["catalog_ids"]
                and row["catalog_id"] not in museum_matches()
                and row["description_role"] not in {"original", "reprint", "album", "attribution"})


def print_museum(query, count=False, review=False):
    items = museum_items(query)
    if review:
        items = [r for r in items if museum_review(r)]
    if not count:
        for r in items:
            print(f'#{r["issue"]} · {r["inventory"]} · {r["date_original"]} · {r["topic"]}', r["url"])
            if r["lat"]:
                print("  Possible scene ·", r["place"], r["lat"], r["lon"])
            else:
                print(" ", r["location_status"])
            for m in museum_matches().get(r["catalog_id"], ()):
                print("  Via", m["publication_url"], "·", m["pastvu_url"], "·", m["evidence"])
            for key, label in (("inventory_code", "Inventory code"),
                               ("production_place_original", "Production place"),
                               ("technique_original", "Technique"),
                               ("dimensions_original", "Recorded size"),
                               ("catalog_ids", "Catalog references"),
                               ("cited_by_pastvu", "PastVu source"),
                               ("mentioned_by_pastvu", "PastVu description"),
                               ("description_role", "Role of the link"),
                               ("compare_pastvu", "Compare"),
                               ("related_items", "Related"), ("check_edition", "Check edition"),
                               ("note", "Note"), ("bibliography", "Reading")):
                if r[key]:
                    print(" ", label, "·", r[key])
    print("Museum records", len(items), "· Direct PastVu citations",
          sum(bool(r["cited_by_pastvu"]) for r in items), "· Cited by our catalog",
          sum(bool(r["catalog_ids"]) for r in items), "· To review",
          sum(map(museum_review, items)), "· Separate from exposure totals")


def search(rows, query="", near=None, years=None):
    aliases = defaultdict(list)
    for s in read_csv("photos.csv"):
        aliases[s["id"]].append(s["place_original"])
    for s in read_csv("publications.csv"):
        aliases[s["photo_id"]].append(" ".join((s["url"], s["source"],
                                               s["locator"], s["publication_id"],
                                               s["source_original"])))
    found = []
    for p in rows:
        if years and (p["year_from"] > years[1] or p["year_to"] < years[0]):
            continue
        if near and p["lat"] is None:
            continue
        d = distance(p, *near[:2]) if near else 0
        if near and d > near[2]:
            continue
        if query:
            body = normalized(" ".join([str(val) for val in p.values()] + aliases[p["id"]]))
            if not all(matches_term(token, body) for token in normalized(query).split()):
                continue
        found.append((d, p))
    return sorted(found, key=lambda x: (x[0], x[1]["year_from"], x[1]["id"]))


def export(rows, folder):
    folder = Path(folder)
    folder.mkdir(exist_ok=True, parents=True)
    collection = dict(type="FeatureCollection",
                      attribution=ATTRIBUTION,
                      features=[feature(p) for p in rows])
    with (folder / "cameras.geojson").open("w", encoding="utf-8") as f:
        json.dump(collection, f, ensure_ascii=False, allow_nan=False)
    with (folder / "catalog.csv").open("w", encoding="utf-8-sig", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]))
        out.writeheader()
        for p in rows:
            out.writerow(dict(p, controls=" ".join(p["controls"])))


def view_type(p):
    if p["aerial"]:
        return "aerial"
    if p["interior"] is None:
        return "unknown"
    return "interior" if p["interior"] else "ground"


def select(rows, *, period=None, pin=None, view=None, max_radius=None, directed=False):
    for p in rows:
        if period and period_of(p) != period:
            continue
        if view and view_type(p) != view:
            continue
        if pin and p["pin_type"] != pin:
            continue
        if directed and p["azimuth"] is None:
            continue
        radius = p["radius_m"] if p["radius_m"] is not None else p["radius_band_m"]
        if max_radius is not None and (radius is None or radius > max_radius):
            continue
        yield p


def reference_rows(query, books=False):
    """Look for a book credit or a potentially shared image without querying the web."""
    terms = normalized(query).split()
    if not terms:
        return []
    items = read_csv("book-index.csv" if books else "overlap.csv")
    results = []
    for r in items:
        words = normalized(" ".join(r.values()))
        number = r["pastvu"].rsplit("/", 1)[-1]
        keys = {number, "p" + number, normalized(r.get("external_id", ""))}
        if not books:
            keys.add(normalized(r["locator"]))
            keys.update(re.findall(r"\b[0-9]{5,}\b", r["url"]))
        if all((t in keys if re.fullmatch(r"p?[0-9]{5,}", t) else matches_term(t, words)) for t in terms):
            results.append(r)
    return results


def print_references(query, count=False, books=False):
    items = reference_rows(query, books)
    if not count:
        for r in items:
            if books:
                print(r["book"], r["edition_year"], "·", r["pastvu"], "·",
                      r["first_year"], r["last_year"], "·", r["topics"],
                      "· Other links to check", r["overlap_links"])
                if r["catalog_urls"]:
                    print("  Museum citations ·", r["catalog_urls"])
                if r["pokryshkin_in_description"] == "true":
                    print("  Description mentions Pokryshkin albums")
            else:
                print(r["pastvu"], "·", r["check"], "·", r["external_id"], r["collection"],
                      r["locator"], "·", r["url"])
    print("Book citations" if books else "Pairs to check", len(items), "· PastVu records",
          len({r["pastvu"] for r in items}), "· Separate from exposure totals")


def main():
    parser = argparse.ArgumentParser(description="Search or export the historical photo catalog of Smolensk.")
    parser.add_argument("query", nargs="?", default="", help="name, ID or URL")
    parser.add_argument("--near", nargs=3, type=float, metavar=("LAT", "LON", "METERS"))
    parser.add_argument("--max-radius", type=float, metavar="METERS",
                        help="only cameras with a known estimate up to this radius")
    parser.add_argument("--period", choices=("prewar", "wartime", "postwar", "mixed"),
                        help="before 1941, 1941–1945, 1946–1979, or crossing those periods")
    parser.add_argument("--source", choices=("all", "additional", "pastvu", "documented"),
                        help="filter by source, including museum and archive descriptions awaiting print comparison")
    status = parser.add_mutually_exclusive_group()
    status.add_argument("--placed", action="store_true", help="only PastVu cards first mapped by this project")
    status.add_argument("--pending", action="store_true", help="only unplaced cards or dates extending past 1979")
    parser.add_argument("--pin", choices=("camera", "scene", "pastvu"), help="filter by what the pin represents")
    parser.add_argument("--view", choices=("ground", "aerial", "interior"),
                        help="ground includes outdoor views from buildings and towers")
    parser.add_argument("--directed", action="store_true", help="only cameras with a bearing")
    parser.add_argument("--count", action="store_true", help="show the number of matches only")
    parser.add_argument("--years", nargs=2, type=int, metavar=("FROM", "TO"))
    parser.add_argument("--book", metavar="TERMS", help="search eight book credits on PastVu")
    parser.add_argument("--overlap", metavar="TERMS", help="find candidate reprints by external ID, URL or PastVu ID")
    parser.add_argument("--series", metavar="ITEM", help="find a museum number, range, imprint, production place, technique, title or URL")
    parser.add_argument("--review", action="store_true", help="with --series, only placed leads without a publication credit")
    parser.add_argument("--album", metavar="TOPIC", help="look up the two 1929–1935 construction albums")
    parser.add_argument("--street", metavar="NAME", help="look up names in the December 1941 street index")
    parser.add_argument("--export", action="store_true", help="export the selection to dist/")
    args = parser.parse_args()
    if (args.pending or args.placed or args.source) and any(t is not None for t in
                                             (args.book, args.overlap, args.series, args.album, args.street)):
        parser.error("Use --source, --placed or --pending with the photograph search")
    if (args.pending or args.placed) and args.source in {"additional", "documented"}:
        parser.error("--pending and --placed cover only PastVu records")
    if args.review and args.series is None:
        parser.error("Use --review with --series ITEM")
    if args.max_radius is not None and (not math.isfinite(args.max_radius) or args.max_radius <= 0):
        parser.error("Use a positive radius in meters")
    if args.book is not None or args.overlap is not None:
        terms = args.book if args.book is not None else args.overlap
        if ((args.book is not None and args.overlap is not None) or not terms.strip() or args.query
                or args.series is not None or args.album is not None or args.street is not None
                or args.period or args.pin or args.view or args.directed or args.max_radius or args.near or args.years or args.export):
            parser.error("Choose --book TERMS or --overlap TERMS on its own or with --count")
        print_references(terms, args.count, args.book is not None)
        return
    if args.series is not None:
        if (not args.series.strip() or args.query or args.album is not None or args.street is not None
                or args.period or args.pin or args.view or args.directed or args.max_radius or args.near or args.years or args.export):
            parser.error("Use --series ITEM on its own or with --count or --review")
        print_museum(args.series, args.count, args.review)
        return
    filters = args.query or args.period or args.pin or args.view or args.directed or args.count or args.max_radius
    if args.album is not None:
        if filters or args.street is not None or args.near or args.years or args.export or not args.album.strip():
            parser.error("Use --album TOPIC on its own")
        print_topics(args.album)
        return
    if args.street is not None:
        if filters or args.near or args.years or args.export or not street_key(args.street):
            parser.error("Use --street NAME on its own")
        print_streets(args.street)
        return
    seed, reports = check()
    records = collect(inventory(seed, reports), seed)
    eligible = (p for p in records if (p["group_id"] is None) == args.pending
                and (not args.placed or p["status"] == "placed")
                and (args.source in (None, "all") or p["origin"] == args.source))
    rows = select(eligible, period=args.period, pin=args.pin, view=args.view,
                  max_radius=args.max_radius, directed=args.directed)
    if args.years and args.years[0] > args.years[1]:
        parser.error("The first year must precede or equal the last year")
    if args.near and (any(not math.isfinite(x) for x in args.near) or args.near[2] <= 0):
        parser.error("Check the coordinates and radius")
    result = search(rows, args.query, args.near, args.years)
    if args.export:
        if not result:
            parser.error("Nothing to export. The previous files have been left untouched.")
        export([p for _, p in result], ROOT / "dist")
        print(len(result), "records · dist/catalog.csv · dist/cameras.geojson")
        return
    if not args.count:
        for d, p in result:
            direction = str(p["azimuth"]) + "°" if p["azimuth"] is not None else ""
            scale = f'≤{p["radius_band_m"]} m' if p["radius_band_m"] else ""
            point = f'{p["lat"]}, {p["lon"]}' if p["lat"] is not None else "unplaced"
            group = "group " + p["group_id"] if p["group_id"] and p["group_id"] != p["id"] else ""
            print(p["id"], f'{d:.0f} m' if args.near else "", p["year_from"], p["year_to"],
                  p["title"], point, p["pin_type"] or "", direction, scale, group, p["url"])
    if args.pending:
        print("Review records", len(result))
    else:
        print("Records", len(result), "· map groups", len({p["group_id"] for _, p in result}))


if __name__ == "__main__":
    main()

