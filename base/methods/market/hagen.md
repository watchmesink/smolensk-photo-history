# A pottery row, a market seller and two different inventories

Start with [the list of 47 records](hagen.csv) and [the nine color views](slides.csv). The lists assess 45 market photographs in СМЗ КП 36357, two more records naming Bazarnaya Square and the small-format color series in СМЗ КП 36519. **One new map entry** comes from this pass, a color view with an independent publication. Four confirmed market citations on PastVu already count there. The 41 other market titles do not identify a square on their own.

## Distinguishing the transfers

The [2021 State Catalog extract](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e) lists N. E. Volosenkova of the Smolensk–Hagen society and accession act 45 of 28 June 2011 for the 47 entries in the first register. It gives act 21 of 16 February 2012 for the nine color entries. Those dates concern the museum objects. The [Hagen correspondence](https://www.freundeskreis-hagen-smolensk.de/de/2010/03/31/ostereichischer-grus-fur-das-staatliche-smolensker-museum/) describes several handovers. A [further transfer](https://www.freundeskreis-hagen-smolensk.de/de/2011/10/02/fotos-von-dr-hanke-aus-salzburg-aus-den-jahren-194343-fur-das-staatliche-smolensker-museum/) included nine color slides from Hans Hanke’s estate, prints, thirteen films and contact prints. Do not assign the whole 36357 inventory to him. [Sergeyev, figures 2–4](https://www.academia.edu/164829825) gives specific credits and also shows Hanke as a subject.

The [market compilation](https://ok.ru/group70000005936877/topic/159856558665965) attributes a handover to 1995–96. One individual panel can be linked to the museum inventory. That does not settle the chain of custody of the other pictures or establish the dates of the museum acts.

## Four identified views from the first inventory

| Item | PastVu source link | What distinguishes this view |
|---|---|---|
| [144](https://goskatalog.ru/portal/#/collections?id=9039482) | [Pottery row](https://pastvu.com/p/785693) | Looking west. The three-storey building along the north side is on the right, with a windowless gable and pipes beyond the pots. See [the south-facing facade](https://pastvu.com/p/759042). |
| [273](https://goskatalog.ru/portal/#/collections?id=9039895) | [Crowd](https://pastvu.com/p/785694) | Looking southwest at the broken upper windows between two projecting gables. Check [the empty row](https://pastvu.com/p/502397) and [the circular ornament](https://pastvu.com/p/287921). |
| [285](https://goskatalog.ru/portal/#/collections?id=9039452) | [Grinder](https://pastvu.com/p/785696) | Looking southeast at a line of small arches ending at the banded shop corner. Compare [the same side of the street](https://pastvu.com/p/670578) and UTHKR006b. |
| [300](https://goskatalog.ru/portal/#/collections?id=9039164) | [Accordion player](https://pastvu.com/p/793988) | Facing north. The crossed poles line up with the blocked lower windows and blind arches above. See [the wider view](https://pastvu.com/p/301030). |

Run `python3 base/methods/market/hagen.py` from the repository root for the relation and direction checks. The code uses the approximate ends of each facade and the published PastVu points. The resulting bearings are 291–314°, 227–248°, 115–162° and 333° through north to 31°, in the order above. For 144 the facade is to the right of the westward heading, as expected. The historical shop line is approximate. No coordinates of the PastVu records were changed.

Three of the PastVu previews crop taller images. The right half of sheet 5 in the compilation (5401801838317), [Aml](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) 824 and Aml 822 match 144, 273 and 300 respectively. At a working width of 390 pixels the projective comparison retains 1,176, 941 and 768 features over 46%, 39% and 37% of the taller images, using the [montage comparison procedure](../ashes/#measurements) with that width. The poses and hands also recur. See [overlap.csv](../../overlap.csv).

### What can be tested without museum scans

For the initial ten, only **144** has a direct citation. The eight small prints 265–272 all have the same generic market title and recorded dimensions 10.5 × 7.5. This includes the seven requested in [issue 7](https://github.com/watchmesink/smolensk-photo-history/issues/7). The internal museum number skips a value between 269 and 270. An adjacent digital number is unsafe as a negative or exposure sequence.

Two pairs deserve particular attention. [291](https://goskatalog.ru/portal/#/collections?id=9039559) repeats the pottery-row wording of 144. [290](https://goskatalog.ru/portal/#/collections?id=9040226) shares the description of local potters’ wares with [145](https://goskatalog.ru/portal/#/collections?id=9039476). In both pairs, the large and small formats have compatible orientations. One pair is upright, the other horizontal. The altered proportions would allow a crop. Check the positions of people and vessels before joining them. The generic horizontal [146](https://goskatalog.ru/portal/#/collections?id=9040161) has at least six smaller prints of a comparable shape. We leave all these links as comparisons.

### The compilation by sheet

Use the IDs in [publications.csv](../../publications.csv). The same post can contain unrelated material.

| OK number | Sheet | Left or full image | Right image |
|---|---:|---|---|
| 5401801749741 | 1 | M412a, also printed on [page 412](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=412) | |
| 5401801779693 | 2 | Two documents concerning trading and prices | |
| 5401801818093 | 3 | UTHKR003a, broom and basket stall | UTHKR003b, corner of the arcade |
| 5401801832941 | 4 | UTHKR004a, hardware | UTHKR004b, man with a milk can |
| 5401801838317 | 5 | UTHKR005a, helmeted man at the market | P785693, museum item 144 |
| 5401801847277 | 6 | Sewing machine and cobbler’s sign. No reliable address | UTHKR006b, boys with pottery by the shop ruins |
| 5401801849581 | 7 | Postcard *Marktleben*, also Aml 705. A small cross at upper left cannot identify the hospital market | |
| 5401801852397 | 8 | HKR008, vendors with milk cans | |

## The color view

HKV004 is fourth in the [Hagen gallery](https://www.freundeskreis-hagen-smolensk.de/de/2011/10/02/fotos-von-dr-hanke-aus-salzburg-aus-den-jahren-194343-fur-das-staatliche-smolensker-museum/). In the Aml copy, 825, the printed German caption credits Hanke and identifies Smolensk. In the 390-pixel comparison, 1,921 features agree across 90% of the Hagen copy. The two publications show one exposure. The date interval 1942–43 follows the handover account. [36519/8](https://goskatalog.ru/portal/#/collections?id=9040602) has a broader date and the only matching market subject in the nine-item series. We have not verified the museum reproduction directly.

A woman carries cloth with a red stripe. Behind her, a truck is on the other side of a wire. The window bottoms are partly filled, leaving two small panes in the upper part of each opening. Compare the [factory facade](https://pastvu.com/p/759042), the [flower seller](https://pastvu.com/p/182009) and the [shop wall](https://pastvu.com/p/793988). Measurements use the top left as the origin.

| Reproduction | Horizontal centers | Horizontal grooves measured vertically | Bay / groove |
|---|---|---|---:|
| HKV004, width 755 | 212, 441 | 19, 37, 54, 72, 89, 107, 125 | 13.0 |
| A0822, width 648 | 211, 403, 589 | 256, 270, 284, 297, 311, 323, 337 | 14.0 |
| HKR008, width 600 | 146, 278, 403 | 8, 18, 27, 36, 46, 55 | 13.7 |
| [П-2968](https://photo.rgakfd.ru/photo/1209956), width 600 | 69, 212, 340, 477 | 2, 12, 21, 31, 40, 49 | 14.5 |

The visible width of an opening is about 42% of the bay in the slide and 39% in the Aml 1301 copy of the factory. For the latter use the rightmost two visible windows in a crop from 50.2% to 99% across and 18.7% to 37.3% down, scaled to 741 pixels wide. This dimensionless check tolerates overall scale. Perspective, weathering and common building details limit its precision. The opening pattern, the wire and the proximity of the traffic favor the **north side of the Lower Market** over the [open field on Tenishevoy](../colour-slides/evidence.md). Both neighboring buildings in the Lower Market have a similar base. The point marks the area with class C, without attributing a particular window or camera angle.

For the other square see the [archive market review](README.md#two-posters-and-a-winter-crossing). П-2943 shows an identifiable kiosk. П-2940 and П-2969 lack enough of that structure to locate them.
