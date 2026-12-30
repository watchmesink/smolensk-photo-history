# Checking 1970s tram photographs

[Track geometry and publication checks](comparisons.md) · [54 album entries](cards.csv) · [Contribute a comparison](https://github.com/watchmesink/smolensk-photo-history/issues/52)

The [TransPhoto album](https://transphoto.org/articles/9196/) lists photographs and film stills together. This index uses the entries whose first displayed year falls in 1970–1979 on the [first](https://transphoto.org/articles/9196/?st=210), [middle](https://transphoto.org/articles/9196/?st=180) and [last](https://transphoto.org/articles/9196/?st=150) relevant pages on 29 December 2026. Page order may change. The individual card IDs identify the sample.

## Which records to check

| Status | Cards | Evidence |
| --- | ---: | --- |
| `review` | 24 | An identifiable site and a date or upper bound in the decade. A new exposure still needs evidence. |
| `check_date` | 6 | The card leaves the upper bound open or extends into the 1980s. |
| `check_reprint` | 7 | A particularly close match in location, subject and publication history. Compare the exposures first. |
| `from_pastvu` | 5 | The card credits a specific PastVu record. |
| `from_transphoto` | 1 | [PastVu 2659526](https://pastvu.com/p/2659526) credits [TransPhoto 1846406](https://transphoto.org/photo/1846406/). |
| `unplaced` | 2 | The caption identifies where a display was copied, without locating the original photograph. |
| `film` | 9 | Frames from films or broadcasts. Keep out of the still photograph count. |

These are metadata checks. None of the 54 records adds a photograph to the seed. Compare car numbers, the traffic and the crop before proposing a match. Multiple cards can reproduce the same negative. No media files are needed for the index.

## Three leads

- **Amelin family photographs.** The captions of [1822939](https://transphoto.org/photo/1822939/) and [1822942](https://transphoto.org/photo/1822942/) name Smolyaninova Street and track repairs. The pins are about 37 m apart. Check whether the work party and the track section agree. The number [77](https://transphoto.org/vehicle/372223/#n442629) may identify a tram retired on 6 June 1977. The comments question the model. The same number may have been used again. The credit alone does not establish a connection to any book.
- **A date conflict in the Planeta album.** [266305](https://transphoto.org/photo/266305/) and [PastVu 1551876](https://pastvu.com/p/1551876) cite the same 1973 album. Both point toward the House of Books from nearly the same spot. PastVu states the book was signed for printing on 21 June 1973. The listing for [car 1](https://transphoto.org/vehicle/359051/#n418183) gives July 1973 as the start of service. Check the identification of the second car, the date field and the actual edition. Two other candidate pairs are [266306](https://transphoto.org/photo/266306/) and [1551877](https://pastvu.com/p/1551877), [266307](https://transphoto.org/photo/266307/) and [1556344](https://pastvu.com/p/1556344).
- **Railway station turning loop.** [1846060](https://transphoto.org/photo/1846060/) identifies [car 33](https://transphoto.org/vehicle/359063/#n418195), in service from November 1972. Check [the other print](https://ok.ru/smolenskgu/album/55094327705624/848903516696) and the [lower panel in volume II](https://ok.ru/smolenskgu/album/55108715806744/902126563096), indexed as `UBX143_56b` in [the book survey](../../provincial/panels.csv). A lower bound alone cannot place this photograph before 1980.

## How to read the fields

- `source_date` keeps the wording on the album page. An explicit range in the description supplies the bounds when available. Broad decade labels keep the whole decade for filtering. Read the original field for “early”, “late” and “circa”. Blank bounds are unknown. Vehicle dates are checks, never automatic corrections.
- `pin_basis=source` uses coordinates from 38 individual TransPhoto pages, rounded to at most six decimals. `source_dir` retains their direction code, including 1 near north. Neither accuracy nor camera position has been independently measured. Five `scene` rows use the tram depot site from seed record `T1917108`. The [Smolensk Museum](https://www.smolensk-museum.ru/novosti/muzeynaya_zhizn/kalendar-istoricheskogo-muzeya-120-let-smolenskomu-tramvayu/) dates the new depot to 1963 and [the route history](https://smoldaily.ru/uvidet-smolensk-i-oplatit-proezd-vzglyanite-na-dostoprimechatelnosti-goroda-iz-okon-tramvaya) places it on Tramvainy Proezd. The specific shed and viewing direction remain unknown. Site reference © [OpenStreetMap contributors](https://www.openstreetmap.org/way/98784404), [ODbL](https://www.openstreetmap.org/copyright).
- `vehicles`, `vehicle_built` and `vehicle_links` follow the order on the card. They can be incomplete. `credit` and `credit_url` identify earlier publications when available. A credit can cover a whole album or post. For example, [2668048](https://pastvu.com/p/2668048), [2668049](https://pastvu.com/p/2668049) and [2668050](https://pastvu.com/p/2668050) link to the same post as [2331603](https://transphoto.org/photo/2331603/).
- `pastvu` records an explicit photograph link in either direction. A link to a vehicle record does not qualify. `compare_pastvu` and `compare_catalog` are shortlists. They prioritize selected publication and subject clues, then nearby records within 170 m, within 46° when a bearing is given and with dates overlapping 1965–1985. Lists stop at five PastVu IDs or three seed IDs. Empty lists provide no evidence of novelty.
