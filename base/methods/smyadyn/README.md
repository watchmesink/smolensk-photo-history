# Two excavations at Smyadyn

[Issue 18](https://github.com/watchmesink/smolensk-photo-history/issues/18) covers **eight 1908 views of the cathedral** and two from the 1974 return. Each 1908 print occurs in [the local album](https://ok.ru/smolenskgu/album/55479658807320) and [Commons](https://commons.wikimedia.org/wiki/Category:Cathedral_of_Saints_Boris_and_Gleb_on_Smyadin). The extra edition of the pier footing has been linked. Two camera estimates replace scene pins. No change in the count of distinct frames.

Run `python3 base/methods/smyadyn/check.py` from the repository root. It reads the published CSV files offline. [ties.csv](ties.csv) records 16 matching details for each of nine print pairs, in pixels from the top left at width 560 with height per copy. These are selected inliers from a SIFT fit. The script refits scale and translation separately on each axis. The low residuals measure the consistency of those selected points. Review the edges, foreground and background separately when adding another print.

## The plates

The [account by N. N. Voronin and P. A. Rappoport](https://acathist.su/2026/08/24/борисоглебский-собор-смядынского-мо-2/) distinguishes the early plan (fig. 9), later trenches (10–11) and reconstructed plan (12). The authors explicitly warn about the drawn spacing of burial niches and authorship of the early plan. These drawings are excluded from the photo count.

| Figure | Catalog ID | Commons | Diagnostic detail |
|---|---|---|---|
| 8 | [O861015819800](https://ok.ru/smolenskgu/album/55479658807320/861015819800) | [03](https://commons.wikimedia.org/?curid=35746742) | South wall, projecting bases across ploughed field |
| 13 | [O861046837272](https://ok.ru/smolenskgu/album/55479658807320/861046837272) | [04](https://commons.wikimedia.org/?curid=35746748) | Opening in fallen masonry |
| 14 | [O861015862040](https://ok.ru/smolenskgu/album/55479658807320/861015862040) | [05](https://commons.wikimedia.org/?curid=35746754) | Northern apse, void under the curve |
| 15 | [O861055850008](https://ok.ru/smolenskgu/album/55479658807320/861055850008) | [06](https://commons.wikimedia.org/?curid=35746767) | Short vertical view, two large stones under a pier base |
| 16 | [O861046837528](https://ok.ru/smolenskgu/album/55479658807320/861046837528) | [07](https://commons.wikimedia.org/?curid=35746777) | Stepped profile of crossing pier |
| 17 | [O861055849752](https://ok.ru/smolenskgu/album/55479658807320/861055849752) | 1974 | Southwest pier viewed from east |
| 18 | [O861046837784](https://ok.ru/smolenskgu/album/55479658807320/861046837784) | [08](https://commons.wikimedia.org/?curid=35746785) | Front of attached half-column |
| 19 | [O861055849496](https://ok.ru/smolenskgu/album/55479658807320/861055849496) | 1974 | Oblique top of the half-column masonry |
| 20 | [O861043287832](https://ok.ru/smolenskgu/album/55479658807320/861043287832) | [09](https://commons.wikimedia.org/?curid=35746790) | Trace of gallery footing and light board at right |
| 21 | [O861043288088](https://ok.ru/smolenskgu/album/55479658807320/861043288088) | [10](https://commons.wikimedia.org/?curid=35746800) | Niches at right, houses across the trench |

[Machulsky](https://pastvu.com/p/307600) shows people across a much wider depression. [The south view](https://pastvu.com/p/367377) includes the far settlement. [The west view](https://pastvu.com/p/367378) places a church on the skyline at left and houses at right. [The altar view](https://pastvu.com/p/367380) shows a standing figure among the walls. None repeats the foreground and framing of plates 8, 13–16, 18, 20 or 21. The three-digit plate numbers in the next source belong to a different publication.

## The Russian Academy archive

The [2015 D. V. Mileev study](https://djvu.online/file/7VyXGGqFzt6ND) gives these references to the photographic department of the scientific archive of the Institute for the History of Material Culture, Russian Academy of Sciences (ФО НА ИИМК РАН). Search the illustration credits at the end of the volume. The printed zero may also be indexed as Cyrillic О.

| Illustration | Print | Negative II | Identified subject |
|---|---|---|---|
| 139 | 0.2425.1 | 74675 | Cathedral excavation, 1908 |
| 140 | 0.2425.18 | 74693 | North wall, also [fig. 3 in the research history](https://acathist.su/2026/10/07/из-истории-археологических-исследов/) |
| 141 | 0.2425.24 | 74699 | West gallery, compare fig. 21 above |

The credits establish three archive references. The gallery has more than one possible camera position. Do not equate 141 and 21 on the strength of the caption alone or assume that a photo of the north wall depicts the northern apse. No consecutive negative numbers were inferred.

## Registration test

Use the [heritage listing](https://ru.wikivoyage.org/wiki/Культурное_наследие_России/Смоленская_область/Смоленск) for a working origin at 54.790082, 32.007617. St Basil's at 54.791125, 32.006700 is 59.0 m west and 116.1 m north, a distance of 130.2 m. [The excavation account for St Basil's](https://acathist.su/2026/08/27/храм-василия-на-смядыни/) reports about 130 m. Distance alone allows translation and rotation. The [2018 field report, pp. 123–131](https://archaeolog.ru/media/books_sov_archaeology/RA_2018_3.pdf#page=125) describes the lack of an earlier general site plan and how the team located the smaller church's foundations. The modern church at [node 13536026102](https://www.openstreetmap.org/node/13536026102) is roughly 73 m north of our origin.

[Rappoport's dimensions](https://arheologija.ru/smolensk-borisoglebskiy-sobor-smyadyinskogo-monastyirya/) are 25.8 × 17 m. His [1993 book, table on orientation, row 17](https://djvu.online/file/3GwWNuZFjc4SD) explicitly corrects **68° magnetic to 74° true** here. This establishes the building axis. We could not verify the north symbol of the original 1908 drawing. Coordinates below are estimates in metres relative to the centre of the main body, positive toward the altar and toward church south.

* Figure 21. The western wall with recessed burials runs along the right. The parallel fabric of the main building is on the left. The damaged near niche described at the northern end supports looking down the gallery toward church south. Reversing the view swaps the sides. With a 4.97 m gallery, place the photographer just inside its western side at (−16.5, −12) looking toward (−14.5, 0). That gives 155°. Looking exactly along the wall gives 164°. The opposite direction of 344° requires a reversed print or different wall identification.
* Figure 17. The source specifies the side of the southwest pier. A representative station (−3, 4) is east of the pier. Use 270° for geographic west. Interpreting east as church east gives 254°. Other pillar photos lack that constraint.

Using 68° instead changes the stations by 2.14 and 0.52 m. Translation dominates. Hold the four PastVu points fixed and treat each compass label as a sector of ±22.5° aimed at one common point. Test a one-metre grid from −90 to +30 m east and −60 to +30 m north. **98 points** fit all four, 31.1–47.7 m from the listing. The smallest maximum angular residual is 10.5° at (−29, −21). Omitting only the altar view makes the listing itself feasible. The original points are estimates and the photographers aimed at different parts of a large ruin. Keep the listing as the nominal centre and use a 100 m uncertainty band for the two cameras. The other eight views retain scene pins.

## Fifteen museum controls

Run `python3 tools/catalog.py --series 5073/40-52` and `python3 tools/catalog.py --series 94/1816-1817`. These are item-level leads. The photographs in the Shchusev collection were not inspected directly.

* **5073/40 and /52** name the well. Check the surrounding ruins and the structure itself against the distant wooden shelter in [392055](https://pastvu.com/p/392055) and close masonry arch of [367376](https://pastvu.com/p/367376).
* **/41–43, /47–48** cover whole or partial cathedral views. Test /42 against the foreground wall in fig. 21 and /43 against the southern PastVu view. **/44 and /46** name channels at the base of masonry. Compare both against fig. 15. **/45** names the southeast pier and south altar chamber. Compare the altar panorama before assigning it.
* **/49–51** cover St Basil's. The [1909 campaign](https://elib.shpl.ru/ru/nodes/66200-kletnova-e-n-o-raskopkah-na-smyadyni-proizvedennyh-smolenskoy-uchenoy-arhivnoy-komissiey-v-sentyabre-1909-g-smolensk-191) is separate. [367375](https://pastvu.com/p/367375) shows a mound. [367374](https://pastvu.com/p/367374) shows a small central pier and figures high at right. [The Commons print](https://commons.wikimedia.org/?curid=77126800) repeats it with a tighter crop. [458095](https://pastvu.com/p/458095) looks across the soil lip. [367379](https://pastvu.com/p/367379) is a later exterior with two observers. The wall in /49 cannot be assigned uniquely. The fresco details in /50–51 might be alternative prints.
* **94/1816–1817** do not name a particular church. Treat both as precinct-level references until the building can be identified.
