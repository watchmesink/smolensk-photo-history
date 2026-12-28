# Reading the seed catalog

The seed is a research snapshot. Submit new work as [reports](../contributions/) so independent contributions can proceed in parallel. The [local export](../CONTRIBUTING.md#search-near-a-camera-position) combines the seed with new, verified exposures in reports.

| File | Unit and use |
|---|---|
| [photos.csv](photos.csv) | One row per exposure. Use `id` to trace the source and verify the camera position. |
| [publications.csv](publications.csv) | One row per publication or panel. Join `photo_id` to `photos.id`. A single exposure can have many publications. A single URL can host several exposures. |
| [sources.csv](sources.csv) | Collections contributing at least one exposure. Counts overlap across sources. The search volume includes repeats and may omit items found by hand. |
| [smolensk-archive.csv](smolensk-archive.csv) | A research guide to 21 collections at the State Archive of Smolensk Region (GASO). Inventory links are counts of references on each collection page. The descriptions do not establish how many usable photos there are. |
| [decades.csv](decades.csv) | Comparison with mapped PastVu records. An interval crossing a decade boundary appears once in “Multiple decades”. |
| [city.geojson](city.geojson) | City boundary for the local validator. Geometry © [OpenStreetMap contributors](https://www.openstreetmap.org/relation/3339993), [ODbL 1.0](https://www.openstreetmap.org/copyright). |

## Camera and dates

- `lat`, `lon` give the camera position in WGS 84. `azimuth` is the clockwise bearing in degrees from true north. `direction` gives the nearest of 16 compass points. Six decimal places preserve calculation results. They imply no survey-grade precision.
- Use `location_class=A` for the strongest physical constraints. B means a reconstruction from landmarks. Open `map_url`, check the reasoning in `evidence` and compare `comparison_urls` and `osm_references`. These last two fields contain space-separated links. Filter `interior=false` for outdoor views.
- `year_from` and `year_to` are inclusive. `date_basis` distinguishes individual dates (I), dates based on series or historical context (S) and intervals spanning multiple decades (U). Read `dating` before using a lower bound as evidence. Some early bounds simply delimit an uncertain historical period.
- A missing PastVu match is provisional. The scope and date of the comparison are in the [source guide](../SOURCES.md).

## Sources

Each primary publication links to a catalog entry, album, forum post or book. Use `locator` for the record number, panel, page or original caption. `source_original`, `place_original` and `collection_original` preserve names in the source language. English names are search aids. The seed retains original Russian field notes and historical spellings. Please write new research in English.

The source of the picture may differ from the publisher of a reproduction. Trace the photographer or archive separately where possible. Do not copy image files, private links or credentials into a report.

