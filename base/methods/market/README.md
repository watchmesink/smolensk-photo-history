# A portrait at the Lower Market

The lower photograph on [PDF page 468 of Boris Menshagin’s memoirs](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=468) shows a local policeman in 1942. The caption places him at the Lower Market. Look above his head in **M468b**. A small white tower has a projecting roof, two rows of three openings, a ledge below and a pole to the left. Where was it?

The [wide photograph in post 1050124](https://smolbattle.ru/threads/г-Смоленск-и-Смоленская-область-1941-1943гг.259/page-14#post-1050124) (**S779054**) shows the same features. The two towers in this view have very different outlines. The taller one on the right has vertical strips of windows and a narrower top. Compare the [linen mill tower](https://pastvu.com/p/303512) and the [mill from the west](https://pastvu.com/p/2002124). The small building's function is unknown.

- The notice board, paired poles and pointed gable in [another view of the market](https://pastvu.com/p/301030) place the crowd on Sennaya Square, today's Kolkhoznaya Square. A different alignment of the sign and roofline distinguishes the exposures.
- In the two views from further west along the street, [P301027](https://pastvu.com/p/301027) and [P2695727](https://pastvu.com/p/2695727), the smaller tower appears to the **right** of the mill tower. The switch constrains the line of sight.
- [P1201013](https://pastvu.com/p/1201013) looks back over the mill garden. A small light patch in the square is a possible reverse view. The copy available for this check is too small to resolve the six openings.

## Reproduce the estimate

From the repository root with Python, NumPy and SciPy installed, run

```sh
python3 base/methods/market/reproduce.py
```

The script uses numeric observations and the [station projection code](../station/geometry.py). The local origin is 54.7900° N, 32.0500° E. Distances are in metres, with positive x east and positive y north. The footprints of the [tall tower](https://www.openstreetmap.org/way/907664624), [main mill](https://www.openstreetmap.org/way/114015377) and [building on the garden side](https://www.openstreetmap.org/way/78390156) set the scale. Heights, vanished buildings, lens parameters and the tiny white patch are estimates.

The numeric observations are in different working crops of the source photographs. Origins are at the top left. The two street views were measured on alternate prints, A0086 for P301027 and OK album 207, item 4 for P2695727. Neither street view counts as an addition.

| Photograph | Working size | What to check |
|---|---:|---|
| S779054 | 1200 × 804 | Short roof between x 563 and 633. Ventilation openings near (592, 310). Tall tower near (891, 245). |
| M468b | 497 × 715 | The near roof edge is cropped. Use the ledge, openings near (258, 74) and pole. |
| P301027 | 514 × 323 | Tall tower near x 80 and short tower near x 164. |
| P2695727 | 229 × 229 | Tall tower near x 91 and short tower near x 113. |
| P1201013 | 246 × 164 | Test the small object near (148, 81) against the two buildings and windows below it. |

In the output, H marks the mill tower, W the small tower, P the pole and N the gable. The lower-case suffixes l, r and k identify successive corners in the street view. We and Wez are the proposed top and base on the opposite side. A, B, C, D, F and J are building corners. Changes in each camera position under alternative fits are given in metres.

The short tower fits near **(86, 525)**. The wide view fits near **(−7, 490)** facing about **70°**. The portrait fits near **(58, 509)** facing about **60°**. Dropping the distant facades moves the portrait camera by about 19 m. Omitting the pole moves it by 2 m. The 50 m bands in the catalog allow for uncertainty in the historic survey and framing. They are estimates.

There is a useful discrepancy. With both marks on the small object withheld from the elevated view, the model predicts the top at (141, 82), about seven pixels left of the proposed object. Omitting the pole, gable and facade ties as well moves the prediction to (149, 81). Both tests use the same approximate initial dimensions. The second fit has fewer constraints. A detailed site plan or a second view from the north could overturn this identification. Keep the portrait's position provisional.

For related work on the [Hagen market series](https://github.com/watchmesink/smolensk-photo-history/issues/7), compare the [market on Tenishevoy Street](https://pastvu.com/p/400478) before assigning an uncaptioned scene. A crowded square and a German sign alone do not identify the market.
## A third view of the white tower

In [Waralbum 196714](https://waralbum.ru/196714/) the man with a mug stands under the same two rows of openings. The broad blank side is now on the **left** of the pierced wall. The ledge continues around the corner. In M468b we see the other side. Run `python3 base/methods/market/portrait.py` for the six extra observations on a 428 × 585 working copy and the alternative fits.

The estimate is **(58, 542), facing 126°**, with a 50 m search band. A different assumption about the rotation of the tower gives 143°. Omitting the openings or the ledge moves the estimate by less than 4 m. Assigning the visible corners as in M468b increases the joint fit cost from 26.11 to 48.96. This supports a position north of the other portrait. A mirrored print or a second similar building would require a new test.
## The north side of Sennaya Square

Two rows of buildings allow a second check, independent of the white tower. Start with the two photographs on [PDF page 412](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=412). The top one, M412a, shows the long three-storey building and a two-storey neighbor. The bottom one, M412b, shows the neighbor, a line of blind arches, a notice in German and a large board. All nine additional views discussed below have publication links under their IDs in [publications.csv](../../publications.csv). The order of portraits in an album cannot locate a new picture by itself.

### The table

Three photographs show different moments around a table. **A1284** includes both the pair of men in **A1294** and the man with a fur collar in **A1307**. The first shows an open book. The second looks towards the middle of the long building. The third shows the two small triangular pediments on the western section. The [prewar postcard of the factory](https://pastvu.com/p/829408) looks the other way along the facade. A [close wartime view](https://pastvu.com/p/759042) shows the partly blocked windows below the cornice.

Run `python3 base/methods/market/factory.py`. The modern [building outline](https://www.openstreetmap.org/way/236241768) gives an approximate frontage and orientation. The model uses five upper windows in the western part followed by seventeen along the rest of the front. It fits the spacing and heights to 164 observations. The link between the three cameras is a soft constraint of 4.5 m. Releasing it moves the estimated positions by 5.7, 3.1 and 2.6 m respectively. The estimate for the wider M412a view also moves east compared with our earlier reading of the square.

### The wire and the kiosks

Look for the low arches in [the accordion player's portrait](https://pastvu.com/p/793988) and [the view with reflections](https://pastvu.com/p/301030). In **A1228** a woman stands beside the wire. In **A1467** a barrow and two men are at the fence. The [account of the market's opening in November 1941](https://nm1925.ru/articles/2017/201712/vospominaniya-o-perezhitom-1941-1944-6780/) mentions barbed wire. The architecture locates the photographs. In **A1288** and **A1310**, compare the diagonal patch of damaged plaster under one arch and the edge of a dark kiosk. The people and the angles change.

Run `python3 base/methods/market/arcade.py`. Its first fit uses 87 marks on the arcades in M412b and the four market views. A six-bay model gives about 4.5 m between openings. The notice boards hide part of the row. Giving the model a seventh opening moves the two fence views east by about 4 m. Moving the kiosk two bays to the east changes both estimates by about 7 m. The 50 m search bands allow for uncertainty in the entire row's position.

| ID | Approximate x, y (m) | Bearing | Marks used in the main fit |
| --- | ---: | ---: | ---: |
| M412a | 41, 495 | 316° | 36 |
| A1284 | 1, 509 | 309° | 22 |
| A1294 | 2, 514 | 320° | 25 |
| A1307 | 1, 510 | 300° | 23 |
| M412b | 5, 487 | 31° | 16 |
| A1228 | 1, 505 | 47° | 20 |
| A1467 | 1, 508 | 46° | 23 |
| A1288 | 43, 510 | 338° | 18 |
| A1310 | 43, 509 | 355° | 10 |

### One photograph in two places on PastVu

The figure with a can, the small cart and the people behind it align in [759038](https://pastvu.com/p/759038) and [2657654](https://pastvu.com/p/2657654). The point on Sennaya Square is about 340 m from the one on Komsomolskaya Street. The taller print A1118 shows more of the three-storey block at the left and a blank gable behind the man's head. All three are excluded from additions. The last trial in `arcade.py` tests whether the block beyond the arches in A1228 and A1467 could be the same building. The alignment is plausible. Another wartime view showing the street junction would be valuable.

[Waralbum 109085](https://waralbum.ru/109085/) shows a different man with glasses and a sack. Compare the blank gable, the band across the wall and the cornice on the right in A1118. The proposed link is weaker than the arch comparison. **MM52_71** has a provisional scene pin and no camera estimate. **A1471** looks towards the opposite side of the square, with a bright corner window and the scalloped outline of four shop fronts to its right. Compare [the winter crowd](https://pastvu.com/p/476584) and [the empty row](https://pastvu.com/p/502397).

## An incomplete facade behind three tables

[П-2968](https://photo.rgakfd.ru/photo/1209956) shows four vendors, a horse and a wall with blocked openings. The proposed location is the north side of the Lower Market, with a scene pin only. Compare the lower storey of the [blind arcade](https://pastvu.com/p/793988), the [wider view](https://pastvu.com/p/301030) and the [Hagen view with milk cans, HKR008](https://ok.ru/starysmole/album/55533650968601/862000633881). The prewar [clothing factory](https://pastvu.com/p/829408) next door has a similar base. In [one wartime view](https://pastvu.com/p/759042) some factory windows still have frames.

A quick spacing check uses photographs scaled to 600 px wide. Estimate the distance between opening centers, then divide by the spacing of the horizontal grooves between them.

| View | Approximate opening centers x, px | Grooves in one clear vertical strip y, px | Bay width in groove spacings |
|---|---|---|---:|
| П-2968 | 69, 212, 340, 477 | 2, 12, 21, 31, 40, 49 at x = 373–425 | 14–15 |
| HKR008 | 146, 278, 403 | 8, 18, 27, 36, 46, 55 at x = 310–362 | 13–14 |

Perspective, blocked openings and the narrow strip of wall all limit this check. The bright post with a sloping cap recalls the wire enclosure in A1228 and A1467. The braced poles with metal bands are visible elsewhere at this market. Together these support a provisional square. They do not determine the stall, the exact building or the camera bearing.

The same address cannot be applied to the rest of the market photographs. The kiosk with two matching posters and taped panes in [П-2943](https://photo.rgakfd.ru/photo/1201316) and [П-2965](https://photo.rgakfd.ru/photo/1209780) connects two inventory runs, but it still needs an address. The portico up a slope in [П-2969](https://photo.rgakfd.ru/photo/1209960) also remains open. See [issue 40](https://github.com/watchmesink/smolensk-photo-history/issues/40).
