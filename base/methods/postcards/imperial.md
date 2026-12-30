# Which photograph belongs to which part of the postcard?

The [panel register](imperial.csv) covers nine Fisher cards and six Petrovsky cards on Wikimedia Commons. We identified **17 city views on 15 cards**. Eleven lead to PastVu and six were already mapped in the additional catalog. A portrait of Glinka has no independent city location. This pass adds comparisons and no new map points.

Use `atlas_id` in the [combined map index](../../atlas.csv). Each `reference` leads to a row in [publications.csv](../../publications.csv) or [overlap.csv](../../overlap.csv). Check `matched_records` for alternative PastVu numbers. The exception to visual comparison is [Fisher no. 12](https://commons.wikimedia.org/?curid=117976285), which cites the [City Duma record](https://pastvu.com/p/322427) as its source. We recorded that citation as `source_credit`.

## Two cards with separate cameras

- [Catholic church and railway station](https://commons.wikimedia.org/?curid=117644086). The left rectangle shows the church from the north. The right view faces west-northwest across tracks at the station. Passengers cross in front of the canopy in a [separate print](https://ok.ru/smolenskgu/album/55142468354072/906937894424) and a [second copy of the montage](https://ok.ru/starysmole/album/55424608174105/858244120601). The second copy yielded 452 correspondences. The [nearby PastVu view](https://pastvu.com/p/231837) has empty tracks. It matches [another print](https://ok.ru/smolenskgu/album/55142468354072/892210389528) with 363 correspondences. Only six survived the same test against the Petrovsky panel and the tree shifts against the windows.
- [Cathedral and powder tower](https://commons.wikimedia.org/?curid=117648211). The left image looks almost north toward Cathedral Hill from today's Bolshaya Sovetskaya Street. The right medallion looks northeast at Kostyrevskaya Tower by the Dnieper. These two cameras are about 850 m apart. Both views repeat on [one card](https://ok.ru/smolenskgu/album/904295032600/936595571480) and [another](https://ok.ru/smolenskgu/album/55130161872920/936594087448). The first has 262 matches across the sheet and the second 259. The [closer street view](https://pastvu.com/p/312975) and [its reprint](https://commons.wikimedia.org/?curid=118925568) agree with each other at 195 points. The left panel places the cathedral differently against the pole and shows a carriage. On the right compare the exposed wall end under the tower with [this view](https://pastvu.com/p/171631).

## Printed dates and photographic dates

[PastVu 1386323](https://pastvu.com/p/1386323) reports a card mailed in October 1899. This gives a possible upper bound on the church exposure. The postmark has not been read independently. The [other PastVu copy](https://pastvu.com/p/977728) and all six editions below retain the same alignment across the central rose window, lancets and lateral roofs. The dates are Commons metadata for the copies.

| Alternative printing | Inliers against the church panel |
|---|---:|
| [Greeting postcard, 1904](https://commons.wikimedia.org/?curid=86363999) | 120 |
| [Suvorin and Sherer no. 9, 1915](https://commons.wikimedia.org/?curid=61260327) | 142 |
| [Dresden Store no. 7](https://commons.wikimedia.org/?curid=116279398) | 65 |
| [J. J. no. 1038](https://commons.wikimedia.org/?curid=85291621) | 154 |
| [Chernyak and Sherer](https://commons.wikimedia.org/?curid=119509848) | 119 |
| [Sherer no. 9](https://commons.wikimedia.org/?curid=115046602) | 172 |

The [Veselukha and Intercession Church card](https://commons.wikimedia.org/?curid=117652318) has one continuous street photograph. [PastVu 1262874](https://pastvu.com/p/1262874) reports censorship in August 1905. The same view in [PastVu 1367043](https://pastvu.com/p/1367043) is credited to a 2013 book. Keep all three publications together.

## Repeat the checks

Use the order of the IDs in `matched_records` for `inliers_440`. A blank means no independent comparison number is reported. The class of evidence matters. Count only the part of the frame present in both copies. For the church, take x 4.6–39.0%, y 6.4–89.0% of the sheet from the top left. For the station, take x 39.8–95.1%, y 7.1–65.4%. For the tower use the full two-view sheet. The IDs in `compare_separately` are geographic or negative controls.

The comparison used previously available copies at 440 pixels wide with cubic interpolation. Apply grayscale CLAHE with a 6 × 6 grid and clip limit 1.8, SIFT with contrast threshold 0.015, a nearest-neighbor distance ratio below 0.84 and a projective fit with a 3-pixel USAC MAGSAC threshold. Counts vary with reproduction quality. Check foreground figures, roof edges and distant trees in addition to the counts. No images are included.
