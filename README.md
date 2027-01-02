# Smolensk in historical photographs

**[Open the interactive map](https://smolensk-production.up.railway.app/) · [Browse 1941–1945](https://smolensk-production.up.railway.app/?from=1941&to=1945&photo=1) · [See additions beyond PastVu](https://smolensk-production.up.railway.app/?view=gallery&source=a&photo=1)**

[Browse Aml’s wartime album](https://smolensk-production.up.railway.app/album.html) · [Explore the Smolensk collection](https://smolensk-production.up.railway.app/archive.html) · [Help identify a place](https://smolensk-production.up.railway.app/archive.html?show=open)

The [map and gallery](web/README.md) are in Russian. Filter by year, collection or camera direction. Click a cluster to zoom in or choose among views from the same place. Each card links to its source. Some records can be viewed only in the original album or catalog.

Explore **Smolensk through 1979** on a single map layer combining [PastVu](https://pastvu.com/) with photographs from other collections. We prioritize prewar and World War II views and welcome photographs of reconstruction and everyday life through the 1970s. The repository stores links and metadata. The [Aml gallery](https://smolensk-production.up.railway.app/album.html) includes a separate record for every file, with [frame references and location links](base/methods/aml-1941/).

**[Pick an issue](https://github.com/watchmesink/smolensk-photo-history/issues) · [Browse 7,184 map groups](base/atlas.csv) · [See additions](base/photos.csv) · [Explore sources](SOURCES.md) · [See work in progress](https://github.com/watchmesink/smolensk-photo-history/pulls)**

The [combined catalog](base/README.md#combined-map) has **7,394 mapped records in 7,184 groups** after grouping known copies. **6,262 groups have a bearing**. The [PastVu index](base/pastvu.csv) keeps every source page, including cards with missing coordinates or dates that may be too late. We mapped [36 originally unplaced PastVu cards](base/pastvu-placements.csv). These are included in the map and tracked separately from new photographs.

The map includes **332 mapped museum descriptions** in the [museum comparison table](base/documented.csv) and **127 archival descriptions** in the [archive table](base/archival-scenes.csv). These pins identify a place from a catalog record or a caption. They remain outside the additional photograph totals until the prints can be compared.

Run `python3 tools/atlas.py` to create a **SQLite database**, a GeoJSON layer and CSV files in `dist/`. The [data guide](base/README.md#combined-map) explains how to inspect groups with conflicting pins or dates.

## Contribute with an agent

Paste this into Codex, Claude Code or another coding agent with access to your GitHub account. Add an issue number at the end if you have a particular assignment in mind.

```text
Clone https://github.com/watchmesink/smolensk-photo-history
Read AGENTS.md and follow the repo’s $smolensk-research skill in
.agents/skills/smolensk-research/SKILL.md.

Choose an open issue. Check its comments and open PRs, then claim a free
batch or one research question you can investigate in about 30 minutes.
Find as many distinct, mappable Smolensk photographs through 1979 as
you can that are missing from the catalog and PastVu. Prioritize prewar
and WWII views. Work autonomously. Keep public links and metadata only.
Do not download photos, thumbnails or scans.

Identify the place. Estimate the camera and bearing when possible.
An identifiable scene is enough for a pin. There is no distance cutoff.
Explain what each pin represents. Check for crops, reprints and mistakes.

I authorize you to comment on the issue, create or reuse my fork, push
a branch to my fork and open or update one PR in English with reproducible
evidence. A useful negative result is welcome. Run the repo checks.
Leave merging to the maintainer. Return the PR link and a short summary.
If there is no verifiable result, release the claim and say where you stopped.
```

You can also [contribute directly](CONTRIBUTING.md). If you have a printed album, know the old street names or can trace a photo to a family collection, even a single confirmed match helps. Write issues, reports and pull requests in English. Keep original spellings, catalog numbers and titles where they help others find the source.

## What counts as evidence?

[This 1941 photograph](https://waralbum.ru/244798/) shows the tops of two tanks by the cathedral steps. The gap between them lines up with the staircase below. That places the photographer on the [upper landing](https://www.openstreetmap.org/?mlat=54.788536&mlon=32.053498#map=20/54.788536/32.053498), looking west-southwest at roughly 245°. [Another view](https://pastvu.com/p/1539956) helps check the shape of the stairs. The catalog counts **W244798** as one exposure across five publications.

A known building can be enough. In [RGAKFD record 1199938](https://photo.rgakfd.ru/photo/1199938), the balconies, stairwell and annex match [another view of the Smolensk Hotel courtyard](https://pastvu.com/p/2012970). The layout of the surrounding buildings in 1943 is less certain. **R1199938** marks the courtyard as a scene and leaves the camera bearing blank.

For an example of how to test a position, see [four views of the old station in 1943](base/methods/station/). Changing one assumption about the building moves the cameras by 14–16 m. For a panorama, [try removing a landmark](base/methods/panoramas/) and compare how far the estimated camera moves. The calculations use only text and numbers.

## Search offline

Use Python 3.10 or later from the repository root. No packages, network access or image files are required. Searches include every mapped source record so you can find alternative dates and pins. Use `--source additional` for new finds, `--source pastvu` for PastVu cards and `--source documented` for [museum records awaiting print comparison](base/README.md#museum-descriptions-on-the-map). The search recognizes English and Russian place names.

```sh
python3 tools/catalog.py W244798
python3 tools/catalog.py --source pastvu P759038
python3 tools/catalog.py --source additional --count
python3 tools/catalog.py --source documented --count
python3 tools/catalog.py --placed
python3 tools/catalog.py --pending --count
python3 tools/catalog.py --near 54.788536 32.053498 10 --years 1941 1941
python3 tools/catalog.py --period postwar --count
python3 tools/catalog.py --years 1970 1979
python3 tools/catalog.py --pin scene
python3 tools/catalog.py --view aerial
python3 tools/catalog.py --view ground --period wartime --count
python3 tools/catalog.py --directed --max-radius 50 --count
python3 tools/catalog.py --street Hauptstrasse
python3 tools/catalog.py --album 12862/8
python3 tools/catalog.py --series 14392/8-11
python3 tools/catalog.py --series 'Ф/266-286'
python3 tools/catalog.py --series P785693
python3 tools/catalog.py --series Kletnova --review
python3 tools/catalog.py --series '*' --review --count
python3 tools/catalog.py --book 'occupation cathedral'
python3 tools/catalog.py --overlap P1148142
python3 tools/catalog.py --export
```

The street lookup searches the [1941 street index](base/streets-1941.csv) by old name, occupation-era name or German search term. The album lookup pairs descriptions in the [1929–1935 construction albums](base/construction-index.csv). The series lookup checks [3,400 museum records](base/README.md#museum-series) for overlapping sources. Search [eight book credits and possible reprints](base/README.md#books-and-possible-reprints) by book, external URL or PastVu ID. The last command builds a CSV and a GeoJSON file in `dist/`. See the [field guide](CONTRIBUTING.md#search-near-a-camera-position) for details.

## What is in the catalog?

Our current estimate is **1,792 distinct exposures** with no identified PastVu match in the [seed catalog](base/photos.csv). The count may change when fuller prints surface, as the [freight yard comparison](base/methods/viaduct/#two-views-of-the-freight-yard) illustrates. Its [2,900 publication records](base/publications.csv) include reprints. One album page can also hold multiple exposures.

| Period | PastVu map records | Additional photographs |
|---|---:|---:|
| Through 1940 | 1,537 | 257 |
| 1941–1945 | 1,577 | 1,328 |
| 1946–1979 | 1,969 | 157 |
| Spanning those periods | 24 | 50 |
| **Total** | **5,107** | **1,792** |

See [periods](base/periods.csv) and [decades](base/decades.csv) for the full breakdown. An uncertain date counts once. PastVu lists [5,160 mapped photographs](https://pastvu.com/ps?f=r!380_geo!1_s!5_t!1_y!1826!1979) whose dates overlap this range. The table excludes 53 records whose latest possible year is 1980 or later. We also check unplaced records for duplicates.

**How many are repeats?** Our [review of PastVu records](base/README.md#repeated-pastvu-records) links 414 mapped records to 204 exposures. Grouping those copies leaves 4,897 records. See the [second pass](base/methods/pastvu/second-pass.md) for the latest 15 decisions. Further copies and composite panoramas make the number of unique exposures uncertain. We keep the original map counts above so they can be checked against the gallery.

**What does a pin mean?** A camera pin estimates where the photographer stood. A scene pin identifies a specific building, intersection or stretch of street when the viewpoint is uncertain. A PastVu pin preserves the original coordinates and its compass direction when known. Only show an arrow when the bearing is supported. There is no maximum radius. Estimated locations and duplicate decisions are open to correction.

[How to contribute](CONTRIBUTING.md) · [Agent instructions](AGENTS.md) · [Research reports](contributions/) · [Where to look](SOURCES.md)

Photographs remain with their respective rights holders. Reference geometry and city boundary © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. The comparison uses a [PastVu](https://pastvu.com/) snapshot checked on 30 December 2026. The invitation to contribute via an agent was inspired by [whales2human](https://github.com/DenisSergeevitch/whales2human).

