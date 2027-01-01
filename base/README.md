# Using the Smolensk photo catalog

The seed is a research snapshot. Submit new work as [reports](../contributions/) so independent contributions can proceed in parallel. The [local export](../CONTRIBUTING.md#search-near-a-camera-position) combines the seed with new, verified exposures in reports.

| File | Unit and use |
|---|---|
| [atlas.csv](atlas.csv) | [Combined map](#combined-map), one display point per group of records. |
| [pastvu-placements.csv](pastvu-placements.csv) | Independent locations for cards without a PastVu pin, with evidence and comparison links. See the [1912 platform](methods/imperial-visit/), [crafts exhibition](methods/exhibition/) and [Profintern factory](methods/pastvu/factory.md). |
| [pastvu.csv](pastvu.csv) | The Smolensk gallery snapshot, including unplaced and late-range cards. |
| [photos.csv](photos.csv) | One row per exposure. Use `pin_type` to distinguish camera positions from scenes. |
| [publications.csv](publications.csv) | One row per publication or panel. Join `photo_id` to `photos.id`. A single exposure can have many publications. A single URL can host several exposures. |
| [sources.csv](sources.csv) | Collections contributing at least one exposure. Counts overlap across sources. The search volume includes repeats and may omit items found by hand. |
| [rgakfd-index.csv](rgakfd-index.csv) | [Russian State Film and Photo Archive](methods/rgakfd/). Original captions, dates, [photographer credits](methods/liberation/survey.md), source links, catalog IDs, matches to PastVu and a separate list of candidate sites. |
| [smolensk-archive.csv](smolensk-archive.csv) | A research guide to 52 collections at the State Archive of Smolensk Region (GASO). Inventory links are counts of references on each collection page. The descriptions do not establish how many usable photos there are. |
| [book-index.csv](book-index.csv) | Source credits for [eight books](#book-credits) found on PastVu. |
| [overlap.csv](overlap.csv) | [Possible reprints](#pair-checks) indexed by publication and PastVu ID. |
| [pastvu-pairs.csv](pastvu-pairs.csv) | [Reviewed pairs of PastVu records](#repeated-pastvu-records) with differing editions, dates or locations. |
| [museum-matches.csv](museum-matches.csv) | Reviewed PastVu copies traced through a publication that credits a museum item. |
| [archival-scenes.csv](archival-scenes.csv) | [Scene pins from archival descriptions](#archival-descriptions-on-the-map) with public locators, date and duplicate checks. |
| [documented.csv](documented.csv) | [Selected museum photographs on the map](#museum-descriptions-on-the-map) with date range, location evidence and comparison notes. |
| [museum-index.csv](museum-index.csv) | Provisional sites and publication checks for [museum series](#museum-series). |
| [museum-citations.csv](museum-citations.csv) | Links in [PastVu sources and descriptions](#reading-pastvu-links-to-museum-records), including items outside the museum index. |
| [construction-index.csv](construction-index.csv) | A subject index linking two museum albums from 1929–1935. It is separate from the photo count. |
| [KARTA album](methods/karta/index.csv) | [Smolensk entries](methods/karta/) from the Piotr Kleeberg collection. Join the mapped rows by exposure ID and check the other place attributions. |
| [Montages and original prints](methods/ashes/montages.csv) | [Historical layers](methods/ashes/) of 69 montages plus a parallel album. Check each date against the unblended print. |
| [Wartime colour slides](methods/colour-slides/slides.csv) | [Cross-checks for two lists](methods/colour-slides/) with 13 repeated views and links to the seed catalog. |
| [Trams before 1944](methods/tram/early/) | [69 listings](methods/tram/early/cards.csv), [73 PastVu comparisons](methods/tram/early/matches.csv) and four unresolved locations. |
| [Trams after 1943](methods/tram/postwar/) | [84 listings through the 1960s](methods/tram/postwar/cards.csv) and [75 comparisons](methods/tram/postwar/matches.csv) including two parts of one panorama. |
| [Tram album](methods/tram/seventies/cards.csv) | [1970s entries](methods/tram/seventies/) including two Amelin family photographs and six direct PastVu links. Separate from the seed. |
| [streets-1941.csv](streets-1941.csv) | A transcription of street and place names in the municipal order of 13 December 1941, with separate German search hints. |
| [periods.csv](periods.csv) | The four mutually exclusive groups are through 1940, 1941–1945, 1946–1979 and ranges crossing those boundaries. |
| [decades.csv](decades.csv) | Comparison with mapped PastVu records. An interval crossing a decade boundary appears once in “Multiple decades”. |
| [city.geojson](city.geojson) | City boundary for the local validator. Geometry © [OpenStreetMap contributors](https://www.openstreetmap.org/relation/3339993), [ODbL 1.0](https://www.openstreetmap.org/copyright). |

## Worked examples

| Research question | Examples |
| --- | --- |
| Where did the photographer stand? | [Four views over Krasny Ruchey](methods/red-creek/), [Station](methods/station/), [Pyatnitsky viaduct](methods/viaduct/), [tram tracks on Pokrovskaya Hill](methods/tram/), [freight yard and linen mill](methods/railway-views/), [two panoramas](methods/panoramas/), [three pairs of street views](methods/street-pairs/) |
| Which structure is visible? | [Dnieper bridges](methods/bridges/), [floods and river transport](methods/river/), [lower market](methods/market/), [eastern wall from the air](methods/aerial/), [two vertical aerial details](methods/vertical/), [a cropped postcard of the same wall](methods/east-wall/) |
| Which address fits the period? | [Labor exchange before and after the move in 1943](methods/blonye/), [dormitory and two schools](methods/institutions/), [a burned building on Dzerzhinskogo](methods/institutions/#a-two-storey-building-on-dzerzhinskogo-street), [two hospitals before 1918](methods/infirmaries/), [wartime camp sites](methods/camps/), [medical school and city hospitals](methods/institutions/medical.md) |
| What if the caption is incomplete? | [Two October visits to Lopatinsky Garden](methods/park/), [Military hospital on Pokrovskaya Hill](methods/hospital/), [civilian hospital](methods/blonye/hospital.md), [October rally](methods/rally/), [city library and contact sheet](methods/err/) |
| Is this a reprint or a change of view? | [The Kalinin plant panorama and the regional archive print](methods/kalinin/), [two riverbank pairs in September 1943](methods/liberation/) |
| Can two plates share a source link? | [NAC references, two moments on Vitebskoye Highway and two Dnieper views](methods/nac/) |

[Five street photographs in May 1943](methods/bolshaya-sovetskaya/) The library windows and the corner across Lenina connect five portraits with a short stretch of sidewalk. Check how well the near wall predicts the distant doorway.

[Where is the second tower?](methods/svirskaya/) Two views over a yard point toward St Michael’s Church. Test the western and southern views using the position of its separate bell tower.

[Oryol or Veselukha?](methods/east-wall/towers.md) Two copies of the same view have pins 393 m apart. Compare the openings in the tower with A0269 and try the offline test.

## Museum descriptions on the map

The map includes a separate group of photographs identified from museum records. Use `origin=documented` in [atlas.csv](atlas.csv), the SQLite view `atlas_documented` or `python3 tools/catalog.py --source documented`. For museum records, the ID joins the prefix `GK` to the State Catalog ID. The original title, inventory number and museum link travel with the pin. Use [documented.csv](documented.csv) for the date interpretation, pin type and comparison notes. Reproduce the site lookup by joining `catalog_id` to [museum-index.csv](museum-index.csv). For views with an estimated camera away from that site, add `offset_east_m` and `offset_north_m` to the site in local metres. The map uses 64,327.92596 m per degree of longitude and 111,319.6577 m per degree of latitude. The uncertainty band describes the camera estimate. Both offsets stay blank for a scene pin.

Each selected record describes an individual photograph with a usable date range and a specific location. Catalog evidence identifies the subject or the photographer’s position. Only records that name or constrain the camera get a camera pin. The check covers inventory credits, known publications, place, event, dates and comparison photographs. No new image files were requested. The original print still needs comparison. Copies may exist on PastVu or elsewhere in the catalog.

The museum review queue still includes these records for print comparison. Exclude `origin=documented` for the map of PastVu and additional photographs alone. The [totals by decade](decades.csv) and [period](periods.csv) exclude this category. If a reviewed record turns out to be a copy, remove it from this list and cross-reference the existing exposure. A confirmed separate photograph can move into the main catalog.

For instance, the [three Gorky camp records](methods/sports/#check-the-records) distinguish two, four and five rows of people. The location is only known to the woodland. The [1969 football record](https://goskatalog.ru/portal/#/collections?id=9070830) names the opposing teams and goalkeeper. The [1970–72 view](https://pastvu.com/p/1574145) has a different attribution. Both remain searchable.

## Archival descriptions on the map

Rows in [archival-scenes.csv](archival-scenes.csv) are another part of `origin=documented`. Their identifiers start with `ARC-`. Select them separately with `SELECT * FROM atlas_documented WHERE id LIKE 'ARC-%'` or [the archive filter](https://smolensk-production.up.railway.app/?source=r&view=gallery).

For an individual photograph, record a public page and a locator on that page, a date within scope, a specific site, independent evidence of the location and an explicit comparison with PastVu. Use the site as a scene marker with empty camera fields unless the caption identifies where the photographer stood. A camera requires a search radius. Only enter an azimuth when independent landmarks constrain the view. Leave out plans, portraits without an identified setting and views whose only connection to the city is the owner, the workplace of the sitter or the title of the exhibition.

The first two [GANISO entries](methods/ganiso/) share a page. The archive position and file identifier distinguish their subjects. A subject match with a different print is a comparison lead. Remove confirmed copies from this layer, retain a reference to the publication and count the underlying photograph once. The additional exposure totals exclude these records. [Four German railway captions](methods/station/east.md#four-archival-descriptions) identify distinct archive entries near the main station and at Smolensk East. Search the named gallery for the title if a page moves.

For an archive that describes only a group of prints, one pin can represent a documented run of leaves at the same site. Keep a separate index to the original leaf numbers, preserve the date of the file and do not assign its digital attachment to an individual leaf. Split different buildings, interior and exterior runs, or separately specified camera positions. Only an individually identified and compared exposure can enter the photograph count. The [Shchusev Museum index](methods/shchusev-5755/) covers 111 files and links 218 numbered leaves and two unnumbered runs to 29 such descriptions.

## Combined map

[atlas.csv](atlas.csv) is ready to import into a GIS with `lon` as X and `lat` as Y in WGS 84. Each row links to one publication. Use `member_ids` to see which source records share that row. The committed table covers the seed and the PastVu snapshot. Rebuild with local contributions by running `python3 tools/atlas.py` from the repository root. This command needs only the Python standard library. It makes four files in `dist/`.

| File | Contents |
|---|---|
| `atlas.csv` | One row per mapped group with an original link, date range and pin. |
| `atlas.geojson` | The same rows as points, longitude first. |
| `records.csv` | Every source record with its own location and date, plus cards held for review. |
| `rgakfd-review.geojson` | [Proposed sites from archive captions](methods/rgakfd/) for review only. The SQLite view `rgakfd_mapped` links published archive records to the map. |
| `smolensk.sqlite` | Tables `atlas`, `atlas_records`, `atlas_publications`, `atlas_notes`, `atlas_pastvu` and `atlas_info`. The views `atlas_mapped`, `atlas_review` and `atlas_conflicts` separate all accepted pins, excluded cards and flagged groups. |

Use `origin=additional` for photographs with no identified PastVu match. `origin=pastvu` identifies PastVu cards. `origin=documented` marks [museum descriptions](#museum-descriptions-on-the-map) and [archive captions](#archival-descriptions-on-the-map). A `P` followed by a number is a PastVu ID. The first step in an audit is to inspect every underlying record and publication.

```sql
SELECT r.id, r.title, r.year_from, r.year_to, r.lat, r.lon, r.direction, p.url, p.locator
FROM atlas_records AS r JOIN atlas_publications AS p ON p.record_id = r.id
WHERE r.group_id = 'P759038';
```

[PastVu](https://pastvu.com/ps?f=r!380_t!1_y!1826!1979) supplied the source metadata for 5,238 cards in region 380 as of 30 December 2026. Their titles, year ranges, coordinates, district labels and direction codes accompany links to the original pages. The [5,160 cards with coordinates](https://pastvu.com/ps?f=r!380_geo!1_s!5_t!1_y!1826!1979) include 53 dated into the 1980s or later (`crosses_1979`). The [other 78 cards](https://pastvu.com/ps?f=r!380_geo!0_s!5_t!1_y!1826!1979) lack a source pin. An `unplaced` card stays off the map. We keep all 5,107 fully dated source pins (`mapped`) available individually.

When a source card lacks coordinates, we can identify a site independently. Use `python3 tools/catalog.py --placed` or the SQLite view `atlas_placements` to see these records. Join `atlas_records.id = 'P' || atlas_pastvu.cid` to compare each identification with the original metadata. Coordinates, directions and district names in `atlas_pastvu` come directly from the snapshot. For a scene pin, the map omits any source bearing. A site may extend over several streets. We count each placement only on the combined map. The original PastVu totals and the number of additional exposures stay unchanged.

On 30 December the gallery still listed the same totals and unplaced IDs as on 29 December. A comparison of the map metadata and a check of the individual card found one changed interval. [Gromovaya Tower](https://pastvu.com/p/399944) moved from 1975 to 1979–1981. Its source pin stays in the database for comparison. The strict count dropped by one.

A `pastvu` pin carries the source coordinates. We have no independent accuracy class for these pins. Compass points become the centers of eight sectors, clockwise from north. A north arrow is 0°. An empty code or `AERO` supplies no horizontal bearing. For uncertain source views, `--view ground` explicitly requires evidence that a view was outdoors and terrestrial.

Only [reviewed copies](#repeated-pastvu-records) share a group. Its lowest numeric ID serves as the group key. The PastVu `locator` gives the card chosen for the title, link and display point. It defaults to the lowest number unless the [comparison notes](methods/pastvu/) favor another location or attribution, or the title explicitly redirects to a verified member of the group. The date range spans the earliest and latest years in all copies. A `dates` flag means no year fits all records, `pins` marks a spread over 100 m, and `bearings` marks conflicting directions. The grouped map suppresses arrows for divergent pins. Where only the bearings disagree it shows a direction only if the [review](methods/pastvu/review.csv) favors a sector with independent evidence. Join SQLite `atlas_notes.group_id` to `atlas.id` for the reasoning by flag. Each section links to controls and lists uncertainties. Use the individual records to investigate disagreements. A map group may still contain a composite, and more duplicates may emerge.

### Two addresses from unplaced cards

- [The Budnikov family portrait](https://pastvu.com/p/1914606) is captioned at their house. The [family publication](https://ok.ru/group/53984550125578/topic/131119308933898) and the [archive account](https://gaso.admin-smolensk.ru/files/405/bud.pdf#page=2) place the household on Tyuremny Lane. The [city directory](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/ulicy-goroda-smolenska/ulica-12-let-oktyabrya/) identifies today's Ulitsa 12 Let Oktyabrya and School No. 7. Compare [the home](https://pastvu.com/p/1914605), [the tile works](https://pastvu.com/p/251056) and [the Officers' Club](https://pastvu.com/p/232646). The [portrait publication](https://ok.ru/group/53984550125578/album/54616411537418/890364246794) and [the exterior](https://ok.ru/group/53984550125578/album/54616411537418/890364246282) fit the respective PastVu prints with 165 of 166 and 121 of 121 mutual pairs. There is no geometrical match between the portrait and exterior. The position follows the caption and covers the stretch of lane south of the school. The parcel is uncertain.
- For the [volunteer depot](https://pastvu.com/p/1425114) see [the Rachevka comparison](methods/rachevka/#the-fire-station). Its assumed continuity from 1906 to 1926 still needs documentary confirmation.

## Repeated PastVu records

The [review](pastvu-pairs.csv) covers 294 selected pairs, including two pairs without pins. Use it to find other editions and check conflicting captions before adopting a location. Run from the repository root.

```sh
python3 tools/pastvu_pairs.py
python3 tools/pastvu_pairs.py P759038
python3 tools/pastvu_pairs.py --conflicts
```

In the mapped subset, 217 links marked `same` connect 414 records in 204 groups. Each group represents one exposure in our current interpretation. A group of three records removes two repeated entries no matter how many links connect them. This accounts for 210 repeats among the 5,107 mapped records. The remaining 4,897 records may contain further duplicates and panoramas assembled from several exposures. The period and decade tables retain the original card counts. We never assign a preferred date or location by averaging conflicting records.

The [second pass](methods/pastvu/second-pass.md) found 15 further reprints among 27 unresolved pairs. The figures above include these decisions. See [measurements and remaining questions](methods/pastvu/second-pass.csv).

| Decision | Treatment | Example |
|---|---|---|
| `same` | Group copies of one exposure, including crops. | The man carrying a can appears in [759038](https://pastvu.com/p/759038) and [2657654](https://pastvu.com/p/2657654). The pins are 340 m apart. |
| `separate` | Retain both exposures. | The truck moves between [301294](https://pastvu.com/p/301294) and [301295](https://pastvu.com/p/301295). |
| `composite` | Keep each panel's identity. | [707028](https://pastvu.com/p/707028) combines [165511](https://pastvu.com/p/165511) and [165512](https://pastvu.com/p/165512). |
| `open` | Leave unresolved pairs separate. | Additional evidence is needed, for example to distinguish a crop from a second shot. |

We compared previously available material using SSCD and local features to find candidates, also checking mirrored prints. A visual review of selected pairs considered transient details such as figures, reflections and shadows along with caption references. A match in a wall or facade alone can connect different exposures. A missing pair simply means there is no recorded decision here.

The numerical columns document the comparison used during review. A robust affine fit on RootSIFT correspondences uses grayscale copies with the long side scaled to 270 pixels. `flip` indicates a mirrored fit, `aligned_cells` counts occupied 5 × 5 pixel cells among inliers and `spread` gives the larger fractional area covered by their convex hull in either record. `median_error_px` is the median residual after alignment. `gray_corr` and `detail_corr` measure intensity and high-frequency agreement over the shared region. For detail we subtract a Gaussian blur with a standard deviation of three pixels. Scores help prioritize review. They do not determine the decision.

Only `mapped` pairs enter the source comparison. `wider` pairs come from the wider search. The combined map groups a reviewed `same` pair once both records have eligible pins, including new placements. `years_disjoint` flags non-overlapping date intervals and `pin_gap_m` estimates distance between map markers, rounded to the nearest metre. Among mapped copies, 11 pairs have disjoint dates and 6 have pins more than 100 m apart. The distance is a review aid. The catalog accepts identifiable places at any radius.

## Books and possible reprints

Use [Old Smolensk](methods/old-smolensk/) for the 2015 chapter ranges and the sources behind Amelin’s collections. Try `python3 tools/old_smolensk.py --page 224` for the houses on Parizhskoy Kommuny Street.

Use these two lookups **before** proposing a new exposure. They contain references to records on [PastVu](https://pastvu.com/). They contribute zero photographs to the additional count.

```sh
python3 tools/catalog.py --book 'occupation cathedral'
python3 tools/catalog.py --book 'liberation railway'
python3 tools/catalog.py --book 'Смоленск 1100'
python3 tools/catalog.py --overlap P1148142
python3 tools/catalog.py --overlap https://ok.ru/smolenskgu/album/55711652970520/870670133272
```

### Book credits

[book-index.csv](book-index.csv) contains 1,014 citations in the **source** field of the city snapshot, including its unplaced records. Search by the key below, the book title, a name, an English subject or a PastVu number.

| Key | Publication as identified from the source | Citations | With an external comparison |
|---|---|---:|---:|
| `occupation` | S. Amelin, D. Ivochkin and I. Trapeznikov, [Смоленск в оккупации, 2015](https://search.rsl.ru/ru/record/01008164060) | 122 | 59 |
| `liberation` | Smolensk Museum Reserve, [В Смоленске освобожденном…, 2008](https://www.smolensk-museum.ru/kiosk/cd-izdaniya/velikaya_otechestvennaya_voyna_na_smolenschine_v_smolenske_osvobozhdennom/) | 46 | 46 |
| `greetings` | D. Ivochkin and I. Trapeznikov, Привет из Смоленска, 2013 | 366 | 332 |
| `return` | D. Ivochkin and I. Trapeznikov, Возвращение в Смоленск, 2015 | 271 | 269 |
| `ethnography` | F. Modestov, Смоленский этнографический альбом, 2000 | 75 | 70 |
| `provincial` | [Губернский город Смоленск, 2008 and 2009](methods/provincial/) | 53 | 51 |
| `anniversary` | Смоленск 1100. Виды города, 1963 | 51 | 51 |
| `photographers` | Yu. Balbyshkin and L. Stepchenkov, Фотографы Смоленщины 1858–1918 гг., 2012 | 30 | 26 |

[The liberation study](methods/liberation/) traces all 46 credits for the 2008 edition, plus seven related views. The [comparison table](methods/liberation/comparisons.csv) records 315 agreements on part or all of a photograph. A further two scenes yielded distinct exposures.

A credit identifies a source named on the record. We have not verified every edition against the printed pages. Keep the [expanded 2020 edition](https://search.rsl.ru/ru/record/01010795490) separate. The `liberation` label follows the shortened form «Смоленск освобожденный» in the credits. The 46 dates include [1948](https://pastvu.com/p/246720) and [1960–1975](https://pastvu.com/p/246702). Check them against the original publication. The two dates in each row are the limits of the PastVu estimate.

The English `topics` are search hints derived from words in the record title. They can miss a landmark, include an incidental reference or conflate names. For instance, a bridge can be an overpass or a river crossing. `catalog_urls` lists Russian State Catalog references in the same source field. The Pokryshkin flag comes from a separate search in the **description**. It does not identify the photographer.

### Pair checks

[Distinguish two fire towers](methods/fire-towers/) by skyline order. The [panorama register](methods/fire-towers/views.csv) connects 27 reproductions to their PastVu views.

[Compare three postcard subjects and 21 Tenisheva Museum records](methods/postcards/reissues.md). The [twelve panels](methods/postcards/tenisheva.csv) include two newly placed interior views and one unresolved crop.

[Match 17 city views on 15 Fisher and Petrovsky cards](methods/postcards/imperial.md). The [panel register](methods/postcards/imperial.csv) connects each view to its own map group.

[overlap.csv](overlap.csv) indexes comparisons between external publications and PastVu. Each line connects **one publication or panel** with **one PastVu page**. The same item may have multiple comparisons. A gallery URL can cover dozens of items. Check its `locator`. For the Aml compilation the link points to the [public forum post](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095). Use the item identifier alongside its number in the survey. The album order can change. These numbers have no relationship to page numbers in the book.

- `reviewed` means we recorded a positive comparison by hand. The [City Duma entry](https://commons.wikimedia.org/?curid=117976285) is marked in the locator as a direct source credit only. One example is the [staircase postcard on OK](https://ok.ru/smolenskgu/album/55711652970520/870670133272) and a [closer crop on PastVu](https://pastvu.com/p/1148142). Align the belfry and the windows before checking shadows.
- `close` and `possible` are two levels of visual similarity in an earlier survey. The closer level required at least 32 matched grid cells spanning 12% of either frame. It also required a median position error of at most 0.7 pixels at comparison size, a greyscale correlation of at least 0.94 and a fine-detail correlation of at least 0.84. Similar buildings, a fixed watermark or neighboring exposures can cause false matches. Recheck before making any claim.
- The survey includes comparison material outside the exact city and year filters. The index omits weaker suggestions, known false positives and indirect links. A missing match here says nothing conclusive about novelty. Check PastVu directly, including [photographs without coordinates](https://pastvu.com/ps?f=r!380_geo!0_s!5_t!1_y!1826!1979).

Keep all contributions text-only. Use descriptions, source and inventory numbers, or observations from material already available to you. Do not download or attach images.

## Construction albums of 1929–1935

Search the [index](construction-index.csv) with `python3 tools/catalog.py --album 12862/8` or `python3 tools/catalog.py --album "Kalinin plant"`. The two inventories of **Новостройки города Смоленска** contain 87 and 100 entries. We grouped the descriptions into 100 topics for research. These are leads for comparison. Matching captions alone cannot establish that the prints show the same exposure.

- `som_12862` and `som_12863` are Smolensk Museum Reserve inventory codes. Each `entry_` link points to a State Catalog of the Museum Fund record. The index covers all 187 entries. The metadata comes from [the open dataset maintained by Infoculture](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e). The links use catalog IDs, which differ from registration numbers.
- `relationship` groups 75 pairs by subject. Twelve more pairs have possible discrepancies or differ in the detail given. Thirteen topics appear only in the second inventory in this comparison. Check the original captions. `identified_as_design` flags 13 items described as reproductions of designs. Exclude these from any count of camera views of the city.
- `compare_pastvu` suggests 73 views to check by subject. In 11 cases `entry_linked_from_pastvu` records a link to the specific museum record in the PastVu source field. For 70 comparisons, we also identified the same view **on OK and PastVu**. The `parallel_ok_publication` field links that second print. We could not visually check the corresponding image in the museum catalog itself. For [the gas station](https://pastvu.com/p/1653583), we now mark the probable square in the combined atlas. The original source has no point.
- A blank field means the index has no comparison for that entry. It says nothing about whether other copies exist. The two inventories sometimes use different street names or describe different stages of a building.

The [print register and comparisons](methods/construction/) cover all 187 entries and 150 pairs of published views. Try `python3 tools/catalog.py --album "Механический цех"` or search by registration number, e.g. `6357291`. The output separates museum descriptions from comparisons of online reproductions.

## Museum series

See [the three stations in four photographs](methods/station/reconstruction.md) for conflicting dates and the distinction between sources and comparisons. The [tower captions](methods/postcards/tower-captions.md) illustrate why one historical name can lead to different points on the map.

The [museum index](museum-index.csv) lists 3,400 objects from 114 series. Search with `python3 tools/catalog.py --series 14392/8-11`, `--series 21951529`, `--series C96147107`, `--series P785693` or `--series Savin`. Use the first two columns to locate a run. Keep Cyrillic suffixes in the item field. `--series 26853/170` returns the complete numbered group, `--series 26853/170б–г` returns the middle three items and `--series 26853/170г` selects one print. A single negative may have prints in several series.

| Issue | Series | Records | Possible scene identified | Direct PastVu citations |
|---|---|---:|---:|---:|
| [#19](https://github.com/watchmesink/smolensk-photo-history/issues/19) | СМЗ КП 30089, postcard sets | 115 | 73 | 0 |
| [#20](https://github.com/watchmesink/smolensk-photo-history/issues/20) | СМЗ КП 37196, linen mill and housing | 45 | 24 | 0 |
| [#21](https://github.com/watchmesink/smolensk-photo-history/issues/21) | ГНИМА ОФ-5661, [M. Kaverznev, September 1952](methods/kaverznev/) | 89 | 88 | 31 |
| [#22](https://github.com/watchmesink/smolensk-photo-history/issues/22) | СОМ 14533, [N. Granovsky, 1963](methods/granovsky/) | 74 | 41 | 1 |
| [#25](https://github.com/watchmesink/smolensk-photo-history/issues/25) | СМЗ КП 22564, [G. D. Dorokhov](methods/tram/dorokhov.md) | 45 | 37 | 0 |
| [#26](https://github.com/watchmesink/smolensk-photo-history/issues/26) | СМЗ КП 38050, [city streets](methods/smirnov/) | 21 | 18 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 14948, early views, occupation postcards and reconstruction | 293 | 241 | 1 |
| [#33](https://github.com/watchmesink/smolensk-photo-history/issues/33) | СОМ 14392, architecture, including 14 catalog objects dated 1919 | 84 | 46 | 0 |
| [#34](https://github.com/watchmesink/smolensk-photo-history/issues/34) | СОМ 13765, war damage and views of churches | 49 | 38 | 1 |
| [#34](https://github.com/watchmesink/smolensk-photo-history/issues/34) | СОМ 18696, occupation views and railway buildings | 42 | 13 | 0 |
| [#8](https://github.com/watchmesink/smolensk-photo-history/issues/8) | СОМ 20280, Mikhail Savin, liberation and rebuilding | 34 | 11 | 1 |
| [#8](https://github.com/watchmesink/smolensk-photo-history/issues/8) | СОМ 6031, the city on 25 September 1943 | 21 | 4 | 0 |
| [#7](https://github.com/watchmesink/smolensk-photo-history/issues/7) | СМЗ КП 36357, Hagen transfer, market, museum and city | 367 | 25 | 5 |
| [#7](https://github.com/watchmesink/smolensk-photo-history/issues/7) | СМЗ КП 36519, color slides and contact prints | 31 | 4 | 0 |
| [#8](https://github.com/watchmesink/smolensk-photo-history/issues/8) and [#38](https://github.com/watchmesink/smolensk-photo-history/issues/38) | СОМ 9243, Smolensk operation and the [October rally](methods/rally/) | 70 | 14 | 0 |
| [#28](https://github.com/watchmesink/smolensk-photo-history/issues/28) | СОМ 9244, destruction, with two views explicitly titled as pre-occupation | 34 | 16 | 0 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | СОМ 9938, Efremenkov prints | 8 | 8 | 0 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | СОМ 20809, railway stations, the former Engelhardt house and churches | 6 | 5 | 0 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | СОМ 21425, prints supplied by V. I. Shchegolev | 41 | 40 | 7 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-5214, Moscow–Smolensk Railway | 6 | 5 | 2 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-5067, city views, houses and fortifications | 7 | 4 | 3 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 13282, numbered occupation postcard copies | 23 | 13 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СМЗ КП 35776, wartime views and eastern wall | 18 | 16 | 0 |
| [#34](https://github.com/watchmesink/smolensk-photo-history/issues/34) | СОМ 17082, wartime damage and liberation | 27 | 19 | 1 |
| [#8](https://github.com/watchmesink/smolensk-photo-history/issues/8) | СОМ 18514, selected Smolensk records | 11 | 2 | 0 |
| [#46](https://github.com/watchmesink/smolensk-photo-history/issues/46) | ГНИМА ОФ-5073, churches and the Smyadyn excavations | 53 | 49 | 6 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-4995, early architectural postcards and the Western Commune | 17 | 15 | 1 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-5020, Verzilov and Suvorin postcards | 18 | 18 | 0 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-1544, Granberg postcards published in Smolensk | 5 | 3 | 0 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-4111, Northern Art Publishing House postcards | 21 | 20 | 0 |
| [#46](https://github.com/watchmesink/smolensk-photo-history/issues/46) | ГНИМА ОФ-5071, wall and gates from the 1870s to 1946 | 21 | 12 | 2 |
| [#46](https://github.com/watchmesink/smolensk-photo-history/issues/46) | ГНИМА ОФ-19, photographs of architecture in the 1920s and 1930s | 11 | 3 | 0 |
| [#46](https://github.com/watchmesink/smolensk-photo-history/issues/46) | ГНИМА ОФ-94, Svir Church and Smyadyn | 5 | 5 | 0 |
| [#46](https://github.com/watchmesink/smolensk-photo-history/issues/46) | ГНИМА ОФ-6172, east wall and churches | 6 | 6 | 0 |
| [#47](https://github.com/watchmesink/smolensk-photo-history/issues/47) | ГНИМА НФ-ОФ-819, Klepikov prints and other architectural views | 33 | 27 | 0 |
| [#23](https://github.com/watchmesink/smolensk-photo-history/issues/23) | ГНИМА НФ-ОФ-668, Rachevka during the 1908 flood | 1 | 1 | 0 |
| [#47](https://github.com/watchmesink/smolensk-photo-history/issues/47) | ГНИМА ОФ-5871, Klepikov’s 1948 survey | 13 | 13 | 11 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-6163, early wall photos and postwar surveys | 13 | 13 | 3 |
| [#47](https://github.com/watchmesink/smolensk-photo-history/issues/47) | ГНИМА НФ-ОФ-79, reconstruction in the 1940s | 11 | 10 | 0 |
| [#47](https://github.com/watchmesink/smolensk-photo-history/issues/47) | ГНИМА ОФ-4834, S. G. Shimansky in the 1950s | 52 | 49 | 8 |
| [#47](https://github.com/watchmesink/smolensk-photo-history/issues/47) | ГНИМА НФ-ОФ-875, Shimansky’s 1955 records | 26 | 25 | 6 |
| [#43](https://github.com/watchmesink/smolensk-photo-history/issues/43) | ГНИМА ОФ-1478, early postcards and reconstruction | 33 | 27 | 0 |
| [#53](https://github.com/watchmesink/smolensk-photo-history/issues/53) | СОМ 14947, Smolensk postcards and historical prints | 475 | 378 | 0 |
| [#53](https://github.com/watchmesink/smolensk-photo-history/issues/53) | СОМ 14538, album of old Smolensk and the province | 220 | 124 | 0 |
| [#53](https://github.com/watchmesink/smolensk-photo-history/issues/53) | СОМ 15494, fortress views and buildings | 86 | 75 | 0 |
| [#53](https://github.com/watchmesink/smolensk-photo-history/issues/53) | СОМ 15744, prints cataloged as 1915 | 10 | 10 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 14923, twelve captured German postcards | 12 | 10 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 18690, German cards including the House of Teachers | 13 | 9 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СМЗ КП 38109, two photographs and nine Berlin cards | 11 | 4 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 13021, German captions in blackletter | 7 | 3 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 19904, bridge, street works, church and ruins | 4 | 3 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 20406, the fortress through ruins | 1 | 0 | 0 |
| [#16](https://github.com/watchmesink/smolensk-photo-history/issues/16) | СМЗ КП 38106, ten cathedral interiors and four outdoor photographs | 14 | 12 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 16799, dated occupation photographs and bomb damage | 13 | 1 | 0 |
| [#34](https://github.com/watchmesink/smolensk-photo-history/issues/34) | СМЗ КП 38953, buildings and streets after liberation | 8 | 4 | 1 |
| [#8](https://github.com/watchmesink/smolensk-photo-history/issues/8) | СОМ 14484, the Dnieper crossings and city ruins | 14 | 4 | 0 |
| [#54](https://github.com/watchmesink/smolensk-photo-history/issues/54) | СОМ 20362, early street photographs and railway views | 23 | 19 | 1 |
| [#54](https://github.com/watchmesink/smolensk-photo-history/issues/54) | ГМИ СПб Инв.№-XII, items 2047–2079, walls, streets and early railway views | 33 | 30 | 14 |
| [#59](https://github.com/watchmesink/smolensk-photo-history/issues/59) | КГОМ1-9725, Vasily Arkashev and the liberation panoramas | 5 | 2 | 1 |
| [#59](https://github.com/watchmesink/smolensk-photo-history/issues/59) | КГОМ1-19117, two church exteriors | 2 | 2 | 0 |
| [#59](https://github.com/watchmesink/smolensk-photo-history/issues/59) | КГОМ1-19210, occupation photographs from 1941 | 8 | 3 | 2 |
| [#59](https://github.com/watchmesink/smolensk-photo-history/issues/59) | КГОМ1-19262, ruins and cathedral interiors in 1942 | 3 | 2 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 13810, captured small prints of the river and fortress | 7 | 4 | 0 |
| [#27](https://github.com/watchmesink/smolensk-photo-history/issues/27) | СОМ 14620, five occupation prints recovered in Königsberg in 1945 | 5 | 5 | 0 |
| [#34](https://github.com/watchmesink/smolensk-photo-history/issues/34) | СОМ 16871, four October 1943 photographs of ruined buildings | 4 | 0 | 0 |
| [#38](https://github.com/watchmesink/smolensk-photo-history/issues/38) | СОМ 11960, D. M. Popov and the liberation rally | 8 | 3 | 0 |
| [#8](https://github.com/watchmesink/smolensk-photo-history/issues/8) | СОМ 18619, July 1941 and four later prints | 5 | 2 | 0 |
| [#60](https://github.com/watchmesink/smolensk-photo-history/issues/60) | СОМ 22378, Zaputryaev and the 1912 exhibition | 3 | 1 | 0 |
| [#60](https://github.com/watchmesink/smolensk-photo-history/issues/60) | КМ ОФ-365, the Flerov family and the 1912 exhibition | 2 | 2 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 27141, State Central Museum of Contemporary History of Russia, Dzerzhinskogo Street | 2 | 1 | 0 |
| [#37](https://github.com/watchmesink/smolensk-photo-history/issues/37) | ДМЦ КП-7626, Tsvetaeva House Museum postcards | 5 | 5 | 0 |
| [#37](https://github.com/watchmesink/smolensk-photo-history/issues/37) | ГЦМСИР ГИК 26853, Smolensk power works and tram photographs of 1923 | 5 | 3 | 1 |
| [#37](https://github.com/watchmesink/smolensk-photo-history/issues/37) | ГЦМСИР ГИК 37926, track work in 1923 | 1 | 0 | 0 |
| [#53](https://github.com/watchmesink/smolensk-photo-history/issues/53) | СМЗ КП 25848, early postcards of Smolensk | 16 | 15 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 34681, State Central Museum of Contemporary History, wartime damage and reconstruction | 12 | 8 | 5 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 19089, State Central Museum of Contemporary History, railway junction | 1 | 1 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 41496, Mikhail Ozyorsky, Smolensk in 1944–46 | 3 | 2 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 47961, State Central Museum of Contemporary History, city views and events | 9 | 1 | 1 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 27334, State Central Museum of Contemporary History, November 1945 | 1 | 1 | 1 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 30116, State Central Museum of Contemporary History, Oktyabr cinema | 1 | 1 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 31652, State Central Museum of Contemporary History, 1943 record and mill workshops | 3 | 2 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | ГЦМСИР ГИК 35259, linen mill workers | 2 | 2 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 35589, State Central Museum of Contemporary History, memorial garden | 1 | 1 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | ГЦМСИР ГИК 35579, Smirnov Square | 1 | 1 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | ГЦМСИР ГИК 31299, Shostakovich in Smolensk | 1 | 1 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 34554, State Central Museum of Contemporary History, depot workers | 1 | 1 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 19530, State Central Museum of Contemporary History, pre-revolutionary postcards | 10 | 8 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | ГЦМСИР ГИК 45094, Smolensk postcards | 16 | 11 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 35799, State Central Museum of Contemporary History, volunteer work on Red Army Square | 2 | 1 | 1 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | ГЦМСИР ГИК 21903, house associated with Stalin | 1 | 0 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 10206, State Central Museum of Contemporary History, ceramics works | 1 | 0 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | 10486, State Central Museum of Contemporary History, market traffic | 1 | 0 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | ГЦМСИР ГИК 43812, city anniversary | 1 | 0 | 0 |
| [#61](https://github.com/watchmesink/smolensk-photo-history/issues/61) | ГЦМСИР ГИК 5914, Smolensk centenary inscriptions | 1 | 1 | 0 |
| [#24](https://github.com/watchmesink/smolensk-photo-history/issues/24) | СОМ 21089, G. V. Starov’s sports collection, Smolensk Museum Reserve | 19 | 7 | 0 |
| [#65](https://github.com/watchmesink/smolensk-photo-history/issues/65) | СМЗ КП 22932, Gorky camp in Krasny Bor | 3 | 3 | 0 |
| [#65](https://github.com/watchmesink/smolensk-photo-history/issues/65) | СМЗ КП 36792, linen mill camps and excursions | 82 | 30 | 0 |
| [#65](https://github.com/watchmesink/smolensk-photo-history/issues/65) | СМЗ КП 36644, children and workers in Krasny Bor | 16 | 16 | 0 |
| [#65](https://github.com/watchmesink/smolensk-photo-history/issues/65) | СОМ 13226, prewar rest home | 1 | 1 | 0 |
| [#65](https://github.com/watchmesink/smolensk-photo-history/issues/65) | СМЗ КП 30732, camp assembly | 1 | 1 | 0 |
| [#66](https://github.com/watchmesink/smolensk-photo-history/issues/66) | СМЗ КП 36887, [N. K. Vostrikova](methods/vostrikova/), 1953–1987, including later comparisons | 90 | 56 | 1 |
| [#62](https://github.com/watchmesink/smolensk-photo-history/issues/62) | ГИМ 81292, Dymchuk acquisition, [State Historical Museum](methods/gim/) | 115 | 94 | 12 |
| [#62](https://github.com/watchmesink/smolensk-photo-history/issues/62) | ГИМ 89430, lithographs by V. Mushketov and two other printed cards | 10 | 2 | 1 |
| [#62](https://github.com/watchmesink/smolensk-photo-history/issues/62) | ГИМ 74154, Scherer, Nabholz and Co., two Smolensk prints | 2 | 2 | 0 |
| [#62](https://github.com/watchmesink/smolensk-photo-history/issues/62) | ГИМ 80787, Scherer, Nabholz and Co., bridge and Catholic church | 2 | 2 | 0 |
| [#62](https://github.com/watchmesink/smolensk-photo-history/issues/62) | ГИМ 96309, general view of Smolensk | 1 | 0 | 0 |
| [#12](https://github.com/watchmesink/smolensk-photo-history/issues/12) | СМЗ КП 37179, [fortress restoration and street views](methods/west-wall/series.md) in the 1950s | 42 | 37 | 0 |
| [#70](https://github.com/watchmesink/smolensk-photo-history/issues/70) | 3416, ММГ К-3416, [Gagarin museum postcard set](methods/postcards/other-sections.md) | 8 | 7 | 0 |
| [#70](https://github.com/watchmesink/smolensk-photo-history/issues/70) | MMKP, Maloyaroslavets museum, [the Dresden and Verzilov prints](methods/postcards/other-sections.md) | 7 | 6 | 0 |
| [#70](https://github.com/watchmesink/smolensk-photo-history/issues/70) | VIEM, [three cards mailed to Torzhok in 1916](methods/postcards/other-sections.md) | 3 | 2 | 0 |
| [#70](https://github.com/watchmesink/smolensk-photo-history/issues/70) | 18623, РОМК КП 18623, Rostov regional museum | 1 | 1 | 0 |
| [#70](https://github.com/watchmesink/smolensk-photo-history/issues/70) | 3590, КХИМ-3590, Kineshma museum | 1 | 1 | 0 |
| [#70](https://github.com/watchmesink/smolensk-photo-history/issues/70) | 21633, ВКМ 21633, Volsk museum | 1 | 1 | 0 |
| [#70](https://github.com/watchmesink/smolensk-photo-history/issues/70) | 12534, ГИММЗ КП 12534, Ulyanovsk family collection | 1 | 1 | 0 |
| | **Total** | **3,400** | **2,150** | **132** |

The [2021 State Catalog snapshot](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e) provides the inventory numbers, dates of objects, titles, dimensions and author fields. The first four series cover items dated from the 1940s through 1979. The index includes all 45 early views in 22564 and all of 38050 except no. 11 from the late 1980s. All 293 objects in 14948 are included for comparison. In this series a later print may bear a much earlier image. For 14392 we kept items 1–94 and 179–184 where available. For 13765 we used 1–37 and 170–181, for 20280 items 1–34 and for 6031 the 21 available records in 31–52. All records from 18696, 36357 and 36519 are included, even those showing artifacts or places beyond Smolensk. For 9243 and 9244 we included every available entry. Items 9243/25, 9243/26 and 36357/255 are absent from this snapshot. Series 21425, 5214 and 5067 include all entries located in this search. [СОМ 21425/41](https://goskatalog.ru/portal/#/collections?id=12534260) is filed in section 12. The [early print study](methods/early-prints/) links eight prints from 9938 and six from 20809. We did not find 9938/5 in the snapshot. For НФ-ОФ-668 we kept only the Rachevka flood item. The other two titles describe plans of a technical school. For КМ ОФ-365 we identified only two exhibition entries in the Smolensk subset, /27 and /66. Both are photographs from the Elbrus district museum. In СОМ 22378 only /2 identifies the [fairground](methods/exhibition/). The live catalog can change. A publication date only bounds the original photograph.

- `location_status=scene` gives a provisional subject location and the evidence to test. The register alone contributes no exposures to the count. Only the [reviewed selection](documented.csv) gets separate map pins based on descriptions. The `after_cutoff` flag covers comparisons dated after 1979. Other records need a closer look at the medium, boundary or location. An entire street without a known segment has no pin.
- `cited_by_pastvu` identifies PastVu pages linking the same museum object in the source field. For the State Historical Museum, use the [object ID crosswalk](methods/gim/identifiers.csv) to check links to its own catalog. Check caption conflicts such as [Kaverznev 229](https://goskatalog.ru/portal/#/collections?id=10459769) and [the west facade](https://pastvu.com/p/784257).
- `mentioned_by_pastvu` identifies 40 objects linked in descriptions. A reference can point to a different photograph. For example, [a prewar Agricultural Institute view](https://pastvu.com/p/231185) links to [the burned building in 1943](https://goskatalog.ru/portal/#/collections?id=29591476).
- `catalog_ids` links to exposures whose publication references already include the museum URL. The strength of each identification is recorded in [the publication locator](publications.csv). A reference based on the caption and series can still require a print comparison.
- [Indirect credits](museum-matches.csv) link a State Catalog object to a publication that explicitly cites it and then to a reviewed PastVu copy. Each line retains all three identifiers and URLs plus the grounds for the match. These links exclude the object from the review queue. They leave the original PastVu credit intact. Two PastVu copies can refer to one object.
- `compare_pastvu` lists views to check by subject, series or author. Of the 2,150 provisional sites, 132 have direct PastVu source links and 9 appear in the catalog’s references. The descriptions identify 20 additional possible publications of the same view. A further 3 are linked through [other reproductions](museum-matches.csv). Of the remaining **1,986 records to review**, 1,940 already have at least one suggested comparison. A blank comparison still requires a PastVu search.
- `related_items` links groups with overlapping subjects within and across the series. `check_edition` suggests a possible bibliographic match. Confirm the original, attribution and printing details. Names and order can repeat across editions.

[Compare 140 occupation-era objects and later copies](methods/postcards/) in twelve museum inventories with [34 published prints](methods/postcards/prints.csv). The guide links to numbered prints, flags church names to verify and separates views of different crossings. [Compare the sequences in СОМ 14948](methods/postcards/editions.md) and check [17 reproductions from Smirnov Square](methods/postcards/square.csv) separately.

### Early prints in Smolensk and St Petersburg

[Issue #54](https://github.com/watchmesink/smolensk-photo-history/issues/54) compares 23 prints in СОМ 20362 with 33 in the State Museum of the History of St Petersburg. See the [street, station and fortress comparisons](methods/early-prints/second.md) with three reproducible camera estimates. Use `python3 tools/catalog.py --series XII-2070-2071` to see both records titled “City station”. Only [the second](https://goskatalog.ru/portal/#/collections?id=22021969) has a direct citation on [PastVu](https://pastvu.com/p/1078114). The St Petersburg museum uses a separate accession number for each print. Here `XII/2079` is a search key for the museum code `ГМИ СПб Инв.№-XII-2079 ф`, accession `ГМИ СПб 192519`.

- [The carriages on Kirochnaya](https://commons.wikimedia.org/?curid=87083372) tie [СОМ 20362/3](https://goskatalog.ru/portal/#/collections?id=11217855) to [XII-2079](https://goskatalog.ru/portal/#/collections?id=22022006) through the Commons credit. The vehicles and shadows agree with [PastVu 1102868](https://pastvu.com/p/1102868). Check this indirect link before treating the Smolensk record as an addition. E04a shows different shadows from the same belfry.
- [The museum title of СОМ 20362/16](https://goskatalog.ru/portal/#/collections?id=11217737) puts a ravine by Vitebskoye Highway. [Old Smolensk](https://web.archive.org/web/20260412063456/https://old-smolensk.ru/?p=35508) links the same record and identifies the fork below Ascension Hill by two monasteries, the stream and the path around the tree. The [published print](https://ok.ru/starysmole/album/55424682033177/885403148313) preserves the old inscription. A [second exposure](https://pastvu.com/p/2494422) shows two people and a long pale roof in the foreground. We use the broader museum date for O885403148313. The proposed 1868–1870 range assumes a link to the railway series.
- [XII-2056](https://goskatalog.ru/portal/#/collections?id=22021976) names Zaaltarnaya Tower. The [PastVu publication](https://pastvu.com/p/1075205) identifies Dolgochevskaya Tower and gives a later date. The provisional pin follows PastVu. Compare the tower outline and moat before using it.

### Reading PastVu links to museum records

The [citation table](museum-citations.csv) records 340 links between 322 PastVu records and 327 Russian State Catalog IDs in the comparison set. Of these, 318 link directly to the State Catalog and 22 use [the State Historical Museum’s identifiers](methods/gim/references.csv). Seven additional museum URLs could not be linked to a State Catalog ID. This includes IDs outside the 2021 metadata snapshot. The shape of a link matters. PastVu lists 250 different objects in the source field and 79 in descriptions. Two occur in both. The labels describe the claims in the text. Images have to be compared separately.

| Relation | How to read it | Example |
|---|---|---|
| `source` | Explicit source link. A single item may be a page with several views. | [The eastern wall](https://pastvu.com/p/783623) |
| `original`, `reprint`, `album` | The description points to the original or negative, another printing or a copy in an album. | [A negative](https://pastvu.com/p/499533), [a colorized print](https://pastvu.com/p/387951), [an album](https://pastvu.com/p/211410) |
| `attribution` | The text discusses authorship or dating of the same view. Check for disagreement. | [M. Savin](https://pastvu.com/p/246726) |
| `other_view`, `other_panel` | A different view or another part of a panorama. Verify whether two parts come from one negative. | [The same street at another date](https://pastvu.com/p/774640), [six panels named in the caption of part six](https://pastvu.com/p/1527688) |
| `related` | An additional reference with no clear assertion of identity. | [See also](https://pastvu.com/p/173196) |

`python3 tools/catalog.py --series '*' --review` keeps only placed museum records without a source credit, a publication in this catalog or a description linking the same view. Narrow it to a number or a name, for example `--series 5073/40-52 --review`. Review the remaining comparisons before counting a photograph. A reference tagged `related` can still point to a reprint.

### Checks that prevent duplicate counts

1. **Questionable dates.** The metadata labels 28 items in 30089/2–16 and /18–32 as 1961. Both opening cards, /1 and /17, are dated 1981. The subjects and their order match [V. Rogachev’s illustrated set from 1981](https://www.prlib.ru/node/366117). Keep these 28 items on hold pending evidence for the medium and date.
2. **Repeated print runs.** Compare 30089/114–132 with /133–151 using an offset of 19. The edition of 27 November 1973 has 19 cards. The edition of 3 April 1970 has 16 and the same subjects as /152–167. See [L. Stepchenkov’s list, entries 13–15](https://www.bipost.org/page.php?id=319). The 1970 views appear on PastVu under [the set’s publisher](https://pastvu.com/p/1097266) without links to these museum records.
3. **Photograph versus publication date.** [Granovsky’s 1963 views](methods/granovsky/) in СОМ 14533 may recur in the 1965 set 30089/33–47. Compare [the Trade Unions club](https://pastvu.com/p/360327) across the two inventories. Check foreground detail, crop and shadows where material is already available.
4. **Crops and different viewpoints.** The 1910 tram accident appears in two PastVu records, [1068083](https://pastvu.com/p/1068083) and [2374188](https://pastvu.com/p/2374188), from the same exposure. [TransPhoto 1216607](https://transphoto.org/photo/1216607/) credits [22564/2](https://goskatalog.ru/portal/#/collections?id=10257953) and matches both. [The side view](https://transphoto.org/photo/2081218/) is a separate exposure. Also check where a link occurs. The description on [748142](https://pastvu.com/p/748142) mentions [22564/4](https://goskatalog.ru/portal/#/collections?id=10257851) as a related image from the same day.
5. **Overlapping albums.** [38050/17](https://goskatalog.ru/portal/#/collections?id=9645318) shows an addition to the former school no. 15. Compare the dates and framing with [12862/52](https://goskatalog.ru/portal/#/collections?id=6609051), [12863/70](https://goskatalog.ru/portal/#/collections?id=6609626) and [PastVu](https://pastvu.com/p/402576). The current school of the same number is elsewhere.
6. **Wartime views copied later.** Search `--series 14948/85-114` and `--series 14948/286-293`. All 38 cards refer to copies of occupation postcards. Even this label needs checking. The title of /87 describes the cathedral after the occupation. Compare [the laundry scene at /106](https://goskatalog.ru/portal/#/collections?id=6610631) with [the German postcard on PastVu](https://pastvu.com/p/1283497). Check the order of the towers at /92–99 against /286–293.
7. **Three runs of twelve.** The 1959 sets [starting at /190](https://goskatalog.ru/portal/#/collections?id=6610877), [/202](https://goskatalog.ru/portal/#/collections?id=6610446) and [/214](https://goskatalog.ru/portal/#/collections?id=6610587) list the same sequence of subjects. Check prints at offsets of 12 and 24 before counting any views.
8. **Two hotels.** [The hotel named for the 13th anniversary of October](https://goskatalog.ru/portal/#/collections?id=6610141) occupied the [former provincial prison](https://pastvu.com/p/1300869) at 2, 12 Let Oktyabrya Street. The [hotel behind the road signs](https://goskatalog.ru/portal/#/collections?id=6611066) on Smirnov Square was [the Smolensk hotel](https://pastvu.com/p/248158).
9. **Two 1812 monuments.** [СОМ 21425/23](https://goskatalog.ru/portal/#/collections?id=6611620) mentions eagles, the church of St Elijah and the late 19th century. [The earlier monument](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/pamyatniki/pamyatnik-geroicheskim-zaschitnikam-smolenska-ot-francuzskih-vojsk-4-5-avgusta-1812-goda/?svSize=1) already had gilt eagles in 1841. The [skyline check](methods/early-prints/) rules out the railway album position and leaves two candidate views.
10. **Attribution and dates.** In СОМ 21425 the museum credits A. Posse specifically for items 1 and 2. V. I. Shchegolev supplied the prints. In ГНИМА ОФ-5214 the dates in the title refer to the railway. Compare [the album view over the station](https://goskatalog.ru/portal/#/collections?id=9636438) with the one [published on PastVu](https://pastvu.com/p/211410).
11. **Excavations at Smyadyn.** The [plate and plan audit](methods/smyadyn/) ties eight pairs, tests two cameras and lists the archive negatives. Use [#18](https://github.com/watchmesink/smolensk-photo-history/issues/18) for 5073/40–52 and 94/1816–1817. N. N. Ushakov and E. N. Kletnova recorded the same precinct. Separate the well, the cathedral and St Basil’s Church. Test the latter against [Kletnova’s report](https://elib.shpl.ru/ru/nodes/66200-kletnova-e-n-o-raskopkah-na-smyadyni-proizvedennyh-smolenskoy-uchenoy-arhivnoy-komissiey-v-sentyabre-1909-g-smolensk-191) on the September 1909 work.
12. **Date conflicts.** The [early survey review](methods/shchusev-early/) connects [5071/7](https://goskatalog.ru/portal/#/collections?id=9541375) with a second publication of the gate. The [album index](methods/shchusev-early/album.csv) links all 15 PastVu cards citing the same library item. The 1888 attribution needs an independent imprint check. For [1544/177](https://goskatalog.ru/portal/#/collections?id=12965226), check the 1900s label against the [opening in September 1913](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/pamyatniki/pamyatnik-blagodarnaya-rossiya-geroyam-1812-goda/). The 1918 anniversary edition in 4995 may also reuse earlier photographs.
13. **Conflicting place names.** [5073/39](https://goskatalog.ru/portal/#/collections?id=9541586) names the Ascension Convent, yet the [church register](https://www.sobory.ru/article/?object=05782) and [783754](https://pastvu.com/p/783754) place the Conception of St Anne at Trinity Monastery. The original title remains searchable. Compare the same elevation with 5661/257.
14. **Wartime damage and restoration.** Try `--series 819/9781-9807` for 27 records credited to Klepikov. The [restoration review](methods/shchusev-restoration/) finds named towers in seven of the 12 fragment records. Use the longer descriptions in that review to test the pier orientation in [5871/204](https://goskatalog.ru/portal/#/collections?id=10993067). The title says northwest, [PastVu](https://pastvu.com/p/783630) says northeast, and [819/14907](https://goskatalog.ru/portal/#/collections?id=19058123) names a northeast pier. Separate the room, the pier and the negative.
15. **Film series by the same photographer.** The 1950s records credited to Shimansky in 4834, 875 and 1478 include 92 items. The [vestibule](https://goskatalog.ru/portal/#/collections?id=9536546) may match [the version credited by PastVu](https://pastvu.com/p/1532759). The hall views 875/5 and 875/6 face opposite directions. Compare both against 4834/989 and 4834/990.
16. **Identical names in different places.** [Perlin](https://djvu.online/file/q747569x5Y6sH) places the dispensary across from school 25. The tuberculosis dispensary in [79/40](https://goskatalog.ru/portal/#/collections?id=19056723) is on Kommunalnaya. The [wartime photograph](https://pastvu.com/p/837426) shows an institution near Blonye. [GASO Р-3292](https://gaso-smolensk.ru/f-r-3292-oblastnoe-gosudarstvennoe-uchrezhdenie-zdravoohranenija-smolenskij-protivotuberkuleznyj-klinicheskij-dispanser-g-smolensk-1920-1941-1943-hhhh/) dates the interruption of the service. Consult administrative records for the move and avoid assigning all years to a single address.
17. **Panoramas in Kaliningrad.** Try `python3 tools/catalog.py --series 'КГОМ1-9725/79–85'` or `--series FN-5509-5515`. Three prints by Vasily Arkashev survive under those numbers in the index. [PastVu 1333444](https://pastvu.com/p/1333444) identifies a panorama made from two frames and links [a smaller print in Smolensk](https://goskatalog.ru/portal/#/collections?id=29590896). Check the telegraph roof and the rubble along the join. The [rally record](https://goskatalog.ru/portal/#/collections?id=28838375) instead gives dimensions for two sheets. Count the exposures only after comparing their content. See [#59](https://github.com/watchmesink/smolensk-photo-history/issues/59) for four inventories and open questions.
18. **Linen mill housing.** [The two skyline tests](methods/linen/) identify the long left block in M361b and R784512 as 12 Bakunina. The [80-flat building under construction in 1959](https://goskatalog.ru/portal/#/collections?id=9070475) probably stood across the road at No. 9.

### Postcard editions and museum codes

[Four Smolensk Museum Reserve inventories](https://github.com/watchmesink/smolensk-photo-history/issues/53) contribute 791 objects. The titles support 595 provisional sites. The other records include 56 outside the boundary, 25 with uncertain or non-photographic media, 34 naming a street without a secure point and 81 awaiting identification. None enters the exposure total through the title alone.

The acquisition number in `inventory`, such as СОМ 14947/1, can differ from the museum’s `inventory_code`, such as Ф/ 286. The public catalog ID in the URL and the register number are two further identifiers. `production_place_original` is where the museum records production of the item. `technique_original` includes the medium and materials. Check these separately from the place and date of photography. Inventory codes may recur at other institutions.

```sh
python3 tools/catalog.py --series 'Ф/266-286'
python3 tools/catalog.py --series 'Ф/560'
python3 tools/catalog.py --series 'Germany collotype'
python3 tools/catalog.py --series '14947/188-193'
```

- **Gallery or hospital.** In inventory order, [Ф/266](https://goskatalog.ru/portal/#/collections?id=6610969) begins a run of 21 Tenisheva Museum items. The last, [Ф/286](https://goskatalog.ru/portal/#/collections?id=6610504), is the first record in acquisition order. The catalog corrects a Talashkino infirmary attribution to the vestibule of the museum in Smolensk. Compare [the three interiors](https://ok.ru/starysmole/album/885089852441/885165706521) with [other views](https://ok.ru/starysmole/album/885089852441/885165706265). A shared title cannot identify a room or match an exposure.
- **Two items numbered 31.** The Veselukha Tower cards [14947/24](https://goskatalog.ru/portal/#/collections?id=6610192) and [14947/126](https://goskatalog.ru/portal/#/collections?id=6610818) carry the same printed number. Their museum dates and places of production differ. Check the publishers and the branches over the wall.
- **A German card among earlier items.** The [Nikolsky Gate postcard Ф/560](https://goskatalog.ru/portal/#/collections?id=6610463) is cataloged as a 9 × 14 collotype from Germany, 1941–1943. Check both the prewar views and the [occupation comparisons](methods/postcards/). A later printing can use an earlier negative.
- **Art reproductions.** Among the views of Nikolsky Gate in 14538, [item 79](https://goskatalog.ru/portal/#/collections?id=6609854) explicitly credits a drawing by V. Mushketov. The album also covers other cities. Test each item independently.
- **Undated photographs.** The snapshot has no date for items 1–85 of 15494. Look for an independently dated printing. Avoid assigning the last item’s date to the whole collection.

### Examples from 1919 and the occupation

- Ten cathedral interiors share a caption. Compare the four [smaller prints](https://goskatalog.ru/portal/#/collections?id=10709955) in СМЗ КП 38106/5–8 (7.5 × 6) with the six [larger prints](https://goskatalog.ru/portal/#/collections?id=10709787) in /9–14 (11 × 7.5). The print sizes may help find reprints. Use the doors, congregation and light to distinguish exposures.
- Four captured cards in СОМ 16799 bear the date 29 December 1942. [One](https://goskatalog.ru/portal/#/collections?id=6611750) places the damage near Smolensk. The [cement store](https://goskatalog.ru/portal/#/collections?id=6611796) and [water tower](https://goskatalog.ru/portal/#/collections?id=6611723) still need independent locations.
- [СМЗ КП 38953/3](https://goskatalog.ru/portal/#/collections?id=24213111) uses the later name Tukhachevskogo. [PastVu 1157850](https://pastvu.com/p/1157850) cites that very record under Dekabristov. For [СОМ 14484/18](https://goskatalog.ru/portal/#/collections?id=6609841), the pin identifies the [Narva barracks](https://www.smolensk-gov.ru/doc/129289) in the distance. Identify the bridge separately.
- [СОМ 9243/68](https://goskatalog.ru/portal/#/collections?id=29591923) refers to a hotel basement. The [archive photograph](https://photo.rgakfd.ru/photo/267374) shows a bomb in front of the Smolensk hotel. Compare 9244/13, which mentions only a basement. Two pre-occupation views in the same inventory show [school no. 28](https://goskatalog.ru/portal/#/collections?id=6611153) and [the Catholic church](https://goskatalog.ru/portal/#/collections?id=6611375).
- [СОМ 14392/8](https://goskatalog.ru/portal/#/collections?id=21951470) and [14392/9](https://goskatalog.ru/portal/#/collections?id=21951529) are the courtyard and street sides of a single house on 20 October 1919. The [four upload records and the museum acquisition](methods/popova/) support one provisional marker for the stove. A second print awaits comparison. Check the [1919 apses](https://pastvu.com/p/355527) and [belfry](https://pastvu.com/p/355523) from the institute archive against 14392/16–17.
- The [Hagen market review](methods/market/hagen.md) compares 45 market titles, two square views and nine color slides. Two pairs of pottery photographs need a crop check. See the orientation and the potters’ wares in 36357/144–145 and 290–291.
- The [Hagen transfer](https://www.freundeskreis-hagen-smolensk.de/de/2011/10/02/fotos-von-dr-hanke-aus-salzburg-aus-den-jahren-194343-fur-das-staatliche-smolensker-museum/) includes nine color slides. The market scene is fourth in the gallery and eighth in the inventory. [V. Sergeyev](https://www.academia.edu/164829825), *Krai Smolensky*, 2026, no. 1, figs. 2–4, identifies 36519/1 and 36357/230–231 as 1942 photographs on Cathedral Hill. Hanke appears in one. Avoid assigning the whole collection to one photographer.
- The [market repost](https://ok.ru/group70000005936877/topic/159856558665965) combines multiple photographs. The right half of sheet 5, OK photo 5401801838317, matches [the pottery row](https://pastvu.com/p/785693). The soldier on the left has a separate catalog record, UTHKR005a. Look for each panel on its own. The market titles in 36357/265–306 give no exact position. Use [the two towers to estimate the camera position](methods/market/) when both are visible. Check both [Sennaya Square](https://pastvu.com/p/301030) and [the upper market](https://pastvu.com/p/400478).
- Check which cinema a caption names. The [former synagogue](https://pastvu.com/p/234675) was the cinema honoring the fifteenth anniversary of October. The [regional broadcaster](https://gtrksmolensk.ru/news/smolenskomu-kinoteatru-oktyabr-ispolnilos-75-let/) distinguishes it from the Oktyabr cinema on Smirnov Square. The [city history](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/dvorec-kultury-zheleznodorozhnikov/) and [Transport Ministry address](https://mintrans.gov.ru/ministry/transport-education/list-institutions/18) help to distinguish the old railway club from the palace opened in 1957.

## Street names in 1941

The [regional archive copy](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf) is **GASO Р-2573, inventory 1, file 1, leaf 43**. Order 44 lists 224 entries in nine sections, with 212 distinct ordered names in this transcription. Some streets and squares appear under more than one section. A row number in this table is a lookup aid.

The first two name fields preserve Russian names with expanded abbreviations and minor spelling normalization. `old_name_original` is the earlier name given in the order. The order does not establish a modern address or whether a change was implemented. The historical names include discriminatory terminology imposed during the occupation.

The document gives German names in Cyrillic. A **?** and `reading_uncertain=true` flag ten difficult readings. Every Latin-script value in `german_search_hint` is a proposed search term reconstructed from the Cyrillic and the meaning of the Russian name. Verify any German spelling against an independent contemporary source before citing it. Search from a checkout with `python3 tools/catalog.py --street "Roter Bach"`.

## Camera and dates

- `lat`, `lon` give the mapped position in WGS 84. `azimuth` is the clockwise bearing in degrees from true north. `direction` gives the nearest of 16 compass points. Six decimal places preserve calculation results. They imply no survey-grade precision.
- `pin_type=camera` indicates a physically constrained camera (A) or an approximate position (B). `pin_type=scene` (C) indicates a specific place in the frame. Scene pins have no camera bearing or radius. A blank bearing is unknown. A value of zero means due north.
- `radius_band_m` is the upper end of a rough camera estimate band, where available. There is no maximum radius. In the summaries `band_10m` and `band_20m` cover estimates up to 10 m and above 10 through 20 m. `wider` includes estimates above 20 m. `unmeasured` counts cameras without a radius. These four numbers plus `scene` sum to `additional_photos`. `with_bearing` is a separate count. No independent survey has verified the errors.
- Open `map_url`, check `evidence` and compare `comparison_urls` and `osm_references`. These last two fields contain space-separated links. `comparison_urls` can include a street history, a dated program or another source for the identification alongside PastVu views. These references add no exposures. Filter `interior=false` for outdoor views. These include photographs taken from aircraft. Use `--view ground`, `--view interior` or `--view aerial` for three separate selections. Aerial scene pins mark an identifiable site on the ground. An aerial camera pin projects an estimated viewpoint onto the map. Count each exposure once, even when a print was published in several overlapping crops.
- `year_from` and `year_to` are inclusive. `date_basis` distinguishes individual dates (I), dates based on series or historical context (S) and intervals spanning multiple decades (U). Read `dating` before using a lower bound as evidence. Some early bounds simply delimit an uncertain historical period.
- A missing PastVu match is provisional. The scope and date of the comparison are in the [source guide](../SOURCES.md).

## Sources

Each primary publication links to a catalog entry, album, forum post or book. Use `locator` for the record number, panel, page or original caption. `source_original`, `place_original` and `collection_original` preserve names in the source language. English names are search aids. The seed preserves Russian field notes and historical spellings. Please write new research in English.

`entries_including_repeats` in [sources.csv](sources.csv) counts records from the initial source surveys. A zero means that the catalog has links added during review without a separately inventoried set of records for that source. It does not imply the archive is empty.

The source of the picture may differ from the publisher of a reproduction. Trace the photographer or archive separately where possible. Do not copy image files, private links or credentials into a report.
