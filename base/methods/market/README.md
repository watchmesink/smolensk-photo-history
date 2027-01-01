# A portrait at the Lower Market

See also the [Hagen market registers](hagen.md) for 47 museum entries, Hanke’s nine color slides and an identification of the seller with a roll of fabric.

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

## Two posters and a winter crossing

The [register of 24 May 1943 photographs](may-1943.csv) covers П-2923, П-2939–2951, П-2964–2972 and П-2985 at RGAKFD. Three have scene pins. The others have no defensible map point yet. Only **П-2943** and **П-2965** are new in this pass. [П-2968](#an-incomplete-facade-behind-three-tables) is already in the catalog at the Lower Market.

On [П-2943](https://photo.rgakfd.ru/photo/1201316) and [П-2965](https://photo.rgakfd.ru/photo/1209780) compare the paired posters and the diagonal tape in different panes. The carts, framing and people change. A second control is [the winter street scene](https://pastvu.com/p/251985). The [discussion of that view](https://forum.smolensk.ws/viewtopic.php?p=7843647#p7843647) places the two lost houses by the Red Cross hospital. The [hospital history](https://smolgazeta.ru/culture/12970-krasnyj-krest-na-ulice-tenishevoj-istoriya-s.html) uses 11 for the hospital address too. We do not assign a modern house number.

| Working copy | What to compare |
| --- | --- |
| Winter, 246 × 164 | On the left a large gable near x 34, small dormer near 62 and corner cap above a projecting bay near 85. On the right a separate gable with an attic light and an A-shaped pole to its left. |
| П-2943, 600 × 409 | From the opposite corner of the long facade, check the cap above the tall windows near x 477, small dormer around 515 and larger gable around 568. The proportions of the intervals are similar but the camera is oblique. |
| П-2965, 416 × 600 | End gable near (188, 21), left eave near (82, 68), divided attic light and pole around (41, 19). The roof rises about 0.44 of the half-span. In the small winter view the right roof rises about 0.4. The pole reaches approximately the ridge level in both views. |

The two roof comparisons are suggestive together. A gable alone would be a weak match. The [bell tower along the side street](https://pastvu.com/p/780865) and [market from the other side](https://pastvu.com/p/400478) help identify the area. The [1941–1943 city map, labels 20 and 21](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=338) and [editorial note 2](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=392) distinguish two trading areas here. There is no evidence for which administrative market collected fees at this kiosk.

### An aerial check

Compare [662355](https://pastvu.com/p/662355) with [the wider copy, S834523](https://smolbattle.ru/threads/г-Смоленск-и-Смоленская-область-1941-1943гг.259/page-17#post-1089354). The nearby apartment block at [4 Tenishevoy](https://www.openstreetmap.org/way/78357381) and the [surgical wing with a rounded corner](https://www.openstreetmap.org/way/99506680) survive. See [the block from the ground](https://pastvu.com/p/251984) and [the clinic](https://pastvu.com/p/352454). The main clinic facade ends before the bright projecting wing. Moving its corner onto the end of that wing would understate the apparent width.

Run `python3 base/methods/market/kiosk.py` with NumPy and SciPy. The code uses the [same axes and projection](../pastvu/#reproduction) as the street junction test. The marks are approximate and the terrain model is level. The fit uses the two buildings and the junction with [Tvardovskogo](https://www.openstreetmap.org/way/27664249). It leaves the mouth of Malo-Engelsovskaya, today's Kovtyukha, out of the fit.

The RMS error is 3.4 pixels. A ray through (524, 238) on the 1200 × 776 copy meets the assumed ground at (291, −1671). Leaving out the Tvardovskogo junction gives (300, −1684). Our scene pin near **(294, −1684)** is on the crossing. It is provisional. The model tests the street layout. It cannot verify the exact houses. In fact, the two partly obscured gable bases estimated by the script lie more than 75 m apart under the flat-ground assumption. A line of sight to the nearer house could easily hide another facade. An uncropped view across the junction, or a plan placing the two roofs on a different street, could change both identifications.

### Tests that did not locate a stall

- [П-2948](https://photo.rgakfd.ru/photo/1201652) has a bicycle against a glazed stand with a projecting roof. The panes lack the same tape and the wall lacks the two posters. The [light screen in П-2945](https://photo.rgakfd.ru/photo/1201322) recurs at the [bucket stall in П-2972](https://photo.rgakfd.ru/photo/1210022). Neither shows the junction.
- [П-2964](https://photo.rgakfd.ru/photo/1209774) also shows flowers. The padded coat has different fastenings and no part of the taped window is visible. A mobile vendor would be insufficient evidence even with a matching coat.
- In [П-2969](https://photo.rgakfd.ru/photo/1209960) the portico stands uphill at left and the fence continues right. A light roof on a side road in the aerial view invites comparison. Its two chimneys and the orientation of its porch need a ground view. [П-2940](https://photo.rgakfd.ru/photo/1201306) shows a garage with a truck below houses at left. [П-2967](https://photo.rgakfd.ru/photo/1209952) has a dark opening on the left but lacks a matching truck, porch or continuous fence. Similar slopes do not establish one address.

See [issue 40](https://github.com/watchmesink/smolensk-photo-history/issues/40) for the initial alternatives.

## A portrait with a named square

The [captioned print](https://ok.ru/smolenskgu/album/911293850904/834877019928) explicitly identifies Bazarnaya Square during the occupation. A [second copy](https://ok.ru/starysmole/album/55583830573081/863581804569) lacks the address. On the existing feature records, 126 of 166 mutual RootSIFT pairs agree with one similarity transform. The matched area covers 45.6% and 43.5% of the two prints, extending over the height of the image. At a 270 px long edge, the fit has scale 0.97, translation about (+7.8, −3.3) px and RMS residual 0.95 px. These two publications count once as O834877019928.

[The street history](https://smolgazeta.ru/problem/5473-kolxoznaya-ploshhad-v-smolenske-ischeznet.html) distinguishes the two markets later incorporated into Kolkhoznaya Square. Compare the western part of the site in [PastVu 2695727](https://pastvu.com/p/2695727), [2695728](https://pastvu.com/p/2695728) and [2695731](https://pastvu.com/p/2695731). The portrait can be placed at the market. Its camera position and direction remain open.
