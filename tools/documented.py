"""Museum and archive records waiting for a comparison of the prints."""
import re
from check import inside, link, need, read_csv, wording


FIELDS = ("catalog_id year_from year_to view location_class radius_m azimuth "
          "evidence checked_pastvu comparison offset_east_m offset_north_m").split()
LABEL = "State Catalog of the Museum Fund, Russia · metadata only"


def entries(raw, known, additions):
    """Reuse the museum register and reject stale links and known duplicate records."""
    register = {r["catalog_id"]: r for r in read_csv("museum-index.csv")}
    # The Gagarin museum gives all eight cards the same title. Its separate
    # description field names the subject. Preserve the title in museum-index.csv.
    labels = {}
    for card in read_csv("methods/postcards/gagarin.csv"):
        key = card["catalog_id"]
        obj = register.get(key)
        need(key not in labels and obj and obj["series"] == "3416" and
             obj["item"] == card["item"] and card["subject_original"].strip(),
             "Review the Gagarin postcard subject " + key)
        labels[key] = card["subject_original"].strip().rstrip(".")
    need(set(labels) == {k for k, obj in register.items() if obj["series"] == "3416"},
         "Missing Gagarin museum description")
    blocked = {r["catalog_id"] for r in read_csv("museum-matches.csv")}
    blocked.update(r["catalog_id"] for r in read_csv("museum-citations.csv")
                   if r["relation"] in {"source", "original", "reprint", "album", "attribution"})
    occupied = {r["url"] for r in additions}
    known_ids = set(known)
    occupied.update(r["url"] for r in read_csv("publications.csv"))
    seen = set()
    for r in raw:
        need(set(r) == set(FIELDS), "Check the columns in documented.csv")
        code = r["catalog_id"]
        need(code in register and code not in seen, "Unknown or repeated museum ID " + code)
        seen.add(code)
        item = register[code]
        url = item["url"]
        need(code not in blocked and url not in occupied and not item["catalog_ids"]
             and not item["cited_by_pastvu"], "Already represented in the atlas " + code)
        need(item["location_status"] == "scene" and item["lat"] and item["lon"],
             "Missing museum site " + code)
        lat, lon = float(item["lat"]), float(item["lon"])
        need(inside(lon, lat), "Outside the city " + code)
        start, end = int(r["year_from"]), int(r["year_to"])
        need(1800 <= start <= end <= 1979 and item["date_original"], "Check dating " + code)
        grade = r["location_class"]
        radius = int(r["radius_m"]) if r["radius_m"] else None
        angle = int(r["azimuth"]) if r["azimuth"] else None
        need(grade in {"A", "B", "C"} and (angle is None or 0 <= angle < 360)
             and (radius is None or radius > 0), "Check camera parameters " + code)
        need(grade != "C" or (radius is None and angle is None), "Scene with camera fields " + code)
        east, north = r["offset_east_m"], r["offset_north_m"]
        need(bool(east) == bool(north), "Supply both camera offsets " + code)
        if east:
            need(grade in {"A", "B"} and radius and angle is not None, "Offsets need camera evidence " + code)
            lat = round(lat + int(north) / 111319.6577, 6)
            lon = round(lon + int(east) / 64327.92596, 6)
            need(inside(lon, lat), "Camera outside the city " + code)
        need(r["view"] in {"ground", "interior", "aerial", "unknown"}, "Check view " + code)
        for text in (r["comparison"], r["evidence"], item["title_original"], item["place"]):
            wording(text)
        refs = r["checked_pastvu"].split()
        need(refs and set(refs) <= known_ids and len(refs) == len(set(refs)),
             "Use distinct PastVu comparison IDs in the city index " + code)
        geo = item["location_sources"].split()
        need(geo, "Missing location evidence " + code)
        for address in geo + [url]:
            link(address)
        controls = list(dict.fromkeys([known[c] for c in refs] + geo))
        view = r["view"]
        heading = labels.get(code, item["title_original"])
        yield dict(id="GK" + code, title=heading, year_from=start, year_to=end,
                   dating=item["date_original"], url=url, locator=item["inventory"], place=item["place"],
                   lat=lat, lon=lon, azimuth=angle, location_class=grade,
                   pin_type="scene" if grade == "C" else "camera", radius_m=None,
                   radius_band_m=radius, interior=None if view == "unknown" else view == "interior",
                   aerial=None if view == "unknown" else view == "aerial",
                   evidence=r["evidence"] + " " + r["comparison"], controls=controls,
                   comparison="Museum description only. Visual match pending.",
                   issue=int(item["issue"]), owner=None, origin="documented", source=LABEL,
                   status="documented")


ARCHIVE_FIELDS = ("id issue source source_original url locator title_original date_original "
                  "year_from year_to view place place_original lat lon location_sources "
                  "checked_pastvu evidence comparison location_class radius_m azimuth").split()


def archive_entries(raw, known, mapped):
    """Archive captions with a named site or viewpoint, pending print comparison."""
    seen_ids = {row["id"] for row in mapped}
    published = {(row["url"], row["locator"]) for row in read_csv("publications.csv")}
    published.update((row["url"], row.get("locator", "")) for row in mapped)
    for row in raw:
        need(set(row) == set(ARCHIVE_FIELDS), "Check the columns in archival-scenes.csv")
        for name, value in row.items():
            if name not in ("radius_m", "azimuth"):
                wording(value)
        code, address, locator = row["id"], row["url"], row["locator"]
        need(re.fullmatch(r"ARC-[A-Z0-9]+(?:-[A-Z0-9]+)+", code) and code not in seen_ids,
             "Invalid or repeated archive ID " + code)
        link(address)
        need(address not in known.values() and (address, locator) not in published,
             "Check for an existing publication of " + code)
        seen_ids.add(code)
        published.add((address, locator))
        start, end = int(row["year_from"]), int(row["year_to"])
        need(1800 <= start <= end <= 1979 and int(row["issue"]) > 0, "Review archive date or issue " + code)
        lat, lon = float(row["lat"]), float(row["lon"])
        need(inside(lon, lat), "Archive scene outside the city " + code)
        grade = row["location_class"]
        angle = int(row["azimuth"]) if row["azimuth"] else None
        radius = int(row["radius_m"]) if row["radius_m"] else None
        need(grade in {"A", "B", "C"} and (angle is None or 0 <= angle < 360),
             "Check archive camera parameters " + code)
        if grade == "C":
            need(radius is None and angle is None, "A scene has no camera fields " + code)
        else:
            need(radius and radius > 0, "A camera needs a search radius " + code)
        view = row["view"]
        need(view in {"aerial", "interior", "ground", "unknown"}, "Check archive view " + code)
        refs = row["checked_pastvu"].split()
        need(refs and len(refs) == len(set(refs)) and all(key in known for key in refs),
             "Use distinct PastVu comparison IDs for " + code)
        sites = row["location_sources"].split()
        for url in sites:
            link(url)
        need(set(sites) - {address} - set(known.values()), "Missing independent location source for " + code)
        controls = list(dict.fromkeys([known[key] for key in refs] + sites))
        yield dict(id=code, title=row["title_original"], year_from=start, year_to=end,
                   dating=row["date_original"], url=address, locator=locator, place=row["place"],
                   lat=lat, lon=lon, azimuth=angle, location_class=grade,
                   pin_type="scene" if grade == "C" else "camera", radius_m=None,
                   radius_band_m=radius, interior=None if view == "unknown" else view == "interior",
                   aerial=None if view == "unknown" else view == "aerial",
                   evidence=row["evidence"] + " " + row["comparison"], controls=controls,
                   comparison="Archive description only. Visual match pending.",
                   issue=int(row["issue"]), owner=None, origin="documented",
                   source=row["source"] + " · metadata only", status="documented")
