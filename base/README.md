# Reading the seed catalog

The seed is a research snapshot. Submit new work as [reports](../contributions/) so independent contributions can proceed in parallel. The [local export](../CONTRIBUTING.md#search-near-a-camera-position) combines the seed with new, verified exposures in reports.

| File | Unit and use |
|---|---|
| [photos.csv](photos.csv) | One row per exposure. Use `id` to trace the source and verify the camera position. |
| [publications.csv](publications.csv) | One row per publication or panel. Join `photo_id` to `photos.id`. A single exposure can have many publications. A single URL can host several exposures. |
| [sources.csv](sources.csv) | Collections contributing at least one exposure. Counts overlap across sources. The search volume includes repeats and may omit items found by hand. |
| [smolensk-archive.csv](smolensk-archive.csv) | A research guide to 21 collections at the State Archive of Smolensk Region (GASO). Inventory links are counts of references on each collection page. The descriptions do not establish how many usable photos there are. |
| [streets-1941.csv](streets-1941.csv) | A transcription of street and place names in the municipal order of 13 December 1941, with separate German search hints. |
| [decades.csv](decades.csv) | Comparison with mapped PastVu records. An interval crossing a decade boundary appears once in “Multiple decades”. |
| [city.geojson](city.geojson) | City boundary for the local validator. Geometry © [OpenStreetMap contributors](https://www.openstreetmap.org/relation/3339993), [ODbL 1.0](https://www.openstreetmap.org/copyright). |

A [worked example at the station](methods/station/) shows why four 1943 views are still outside the seed. It includes a reproducible test and numerical observations.

## Street names in 1941

The [regional archive copy](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf) is **GASO Р-2573, inventory 1, file 1, leaf 43**. Order 44 lists 224 entries in nine sections, with 212 distinct ordered names in this transcription. Some streets and squares appear under more than one section. A row number in this table is a lookup aid.

The first two name fields preserve Russian names with expanded abbreviations and minor spelling normalization. `old_name_original` is the earlier name given in the order. The order does not establish a modern address or whether a change was implemented. The historical names include discriminatory terminology imposed during the occupation.

The document gives German names in Cyrillic. A **?** and `reading_uncertain=true` flag ten difficult readings. Every Latin-script value in `german_search_hint` is a proposed search term reconstructed from the Cyrillic and the meaning of the Russian name. Verify any German spelling against an independent contemporary source before citing it. Search from a checkout with `python3 tools/catalog.py --street "Roter Bach"`.

## Camera and dates

- `lat`, `lon` give the camera position in WGS 84. `azimuth` is the clockwise bearing in degrees from true north. `direction` gives the nearest of 16 compass points. Six decimal places preserve calculation results. They imply no survey-grade precision.
- Use `location_class=A` for the strongest physical constraints. B means a reconstruction from landmarks. Open `map_url`, check the reasoning in `evidence` and compare `comparison_urls` and `osm_references`. These last two fields contain space-separated links. Filter `interior=false` for outdoor views.
- `year_from` and `year_to` are inclusive. `date_basis` distinguishes individual dates (I), dates based on series or historical context (S) and intervals spanning multiple decades (U). Read `dating` before using a lower bound as evidence. Some early bounds simply delimit an uncertain historical period.
- A missing PastVu match is provisional. The scope and date of the comparison are in the [source guide](../SOURCES.md).

## Sources

Each primary publication links to a catalog entry, album, forum post or book. Use `locator` for the record number, panel, page or original caption. `source_original`, `place_original` and `collection_original` preserve names in the source language. English names are search aids. The seed retains original Russian field notes and historical spellings. Please write new research in English.

The source of the picture may differ from the publisher of a reproduction. Trace the photographer or archive separately where possible. Do not copy image files, private links or credentials into a report.

