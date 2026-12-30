# Which side of the tracks?

**One further exposure, A0777.** Only the very edge of the belfry and a ruined two-storey building suggest a place. A second photograph, A0294, locates that building beyond the south platform of Smolensk station. We have moved A0294 about 47 m west and slightly north. Both photographs have a 50 m band. The estimates describe the photographer's position. No measurement of the building survives in this calculation.

## A row of chimneys

Search [the publication list](../../publications.csv) for Aml's numbers 294 and 777. The [album index](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) is the way into both. The numbers refer to positions in a particular album, independent of book page numbers.

* In A0294 look over the line of tank cars. From left to right the heads of Sts Peter and Paul, St Barbara and its angular bell tower identify the [Gorodyanka complex](https://pastvu.com/p/643663). Farther right seven groups of chimney pots lead up to a light gable with an open triangular frame. A slender pole cuts the row of chimneys. A tree rises above the nearer end.
* A0777 shows the same gable, tree, changes in chimney height and the wide pair of flues. The vehicles no longer intervene. On 485 px wide grids the seven chimneys alone predict the tip of the gable at (146.8, 138.1), against (143, 135) measured. Omitting each chimney in turn predicts it within 2.5 px. The same transform puts the church spire outside the left margin, 27 px away from its observed tip at (11, 100). There is parallax between the ruin and the more distant church.
* The camera model takes the belfry about 36 m west of the center of the old church. Its estimated tip height of 38.7 m comes from the larger set of comparisons below. The ruin's orientation, height, pitch, spacing of flues and distance are fitted with broad priors. A line through the two positions of the belfry cannot by itself determine a place.

| Test in [gable.py](gable.py) | A0294 east / north, m | A0777 east / north, m |
|---|---:|---:|
| 28 marks and rail directions | −985 / 852 | −969 / 826 |
| Omit the rail constraints | −971 / 856 | −963 / 835 |
| Omit all seven chimney tops | −982 / 852 | −962 / 818 |
| Omit the belfry in A0777 | −976 / 850 | −974 / 830 |
| Force the ruin about 37 m farther east | −966 / 847 | −949 / 815 |

The fourth fit predicts the withheld tip at (19, 86), 16 px from the observed position. It is an imperfect check. The fifth fit costs 21.2 against 15.3 for the reference. The imposed east coordinate applies to the **ruin**, independent of the station length in [the 1943 study](README.md). The reference gives 133° and 154° respectively. A shared location cannot establish a shared day. Both keep the broad wartime interval.

## A Hungarian hospital train

On 30 December 2026 the [Fortepan search for Szmolenszk](https://fortepan.hu/hu/photos/?q=Szmolenszk) gave 15 text records. Eight name places in Moscow. Seven concern Smolensk in the 1942 material donated by József Reményi. The [Index discussion of 10 July 2022, post 122363](https://forum.index.hu/Article/showArticle?na_order=12634&na_start=33633&na_step=500&t=9204653) identifies the station and two of the churches.

[The 30-row table](fortepan.csv) includes those 15 and the intervening records in the range [257783](https://fortepan.hu/hu/photos/?id=257783) through [257804](https://fortepan.hu/hu/photos/?id=257804). Five photographs of captured tanks are cataloged in Toruń. Three later station photographs are in Roslavl. Seven have no city. For example, [257790](https://fortepan.hu/hu/photos/?id=257790) gives a BT-5 tag but no location. A line of tanks also appears in Smolensk and cannot place this photograph. The research used text for these adjacent cards.

Six of the seven Smolensk exposures repeat [P1594442](https://pastvu.com/p/1594442), [P1594443](https://pastvu.com/p/1594443), [P1594444](https://pastvu.com/p/1594444), [P1594445](https://pastvu.com/p/1594445), [P1594447](https://pastvu.com/p/1594447) and [P1594448](https://pastvu.com/p/1594448). The checks used earlier comparison copies on 453-pixel grids. Convert to grayscale, resize with cubic interpolation, use local histogram equalization (CLAHE 1.8 on six by six tiles) and SIFT with a contrast threshold of 0.015. Keep the nearest descriptor if its distance is below 0.84 of the next. Count inliers after fitting a homography with OpenCV USAC_MAGSAC at 3 px. The six matches gave 783–1,331 inliers with broad coverage of the ground, trains or buildings. Numbers can vary with software versions.

[257793](https://fortepan.hu/hu/photos/?id=257793) has two sheds, wagons and a lattice mast. The [bare ground photograph](https://pastvu.com/p/1364112) repeats [P301675](https://pastvu.com/p/301675) and A0633. Its 43 inliers with 257793 concentrate on the architecture. A second [view](https://pastvu.com/p/288780) gives 15. Different space between mast, apse and spire and changes in the foreground support keeping NT257793 as one additional photograph. The order of churches alone does not distinguish it.

### Camera checks

The [building model](gorodyanka.py) uses the [eastern](https://www.openstreetmap.org/way/236385460) and [western](https://www.openstreetmap.org/way/97886916) footprints. The tips, gallery, stairs and upper openings refer to the complex before restoration. The [steps test](steps.py) uses the [porch arch](https://pastvu.com/p/420544) and [end of the stairs](https://pastvu.com/p/356160) to supplement views from beyond the tracks. NT257793 gives (−783, 804), bearing 195°. Removing the three tips shifts the position 5.1 m and removing the stairs 4 m. These are sensitivity tests with fixed assumptions about the buildings.

[The color exposure](https://sobory.ru/photo/374795) appears again as S796076. Its telegraph pole is to the left of the church. In the [square view](https://ok.ru/starysmole/album/55424682033177/862794595097) the pole passes the belfry on the right. [P643663](https://pastvu.com/p/643663) shows it crossing the church. The [track test](tracks.py) gives (−934, 827) at 135° for the color view and (−926, 834) at 140° for the square one. Removing the power station chimneys and telegraph pole moves the square view by 13.8 m. Changing the church axis from approximately 86° to 88° shifts both about 8 m. Keep the bands when comparing pins. A source number identifies a publication and can differ from the principal ID used on the map.

## Pyatnitsky road viaduct

[Waralbum 55760](https://waralbum.ru/55760/) cites the [oblique view](https://pastvu.com/p/359645). The [1941 episode](https://web.archive.org/web/20130726180302/http://rkka.pskov.ru/Smolensk/smolensk_09.htm) includes two straight and two diagonal views. Match the white end of the shed, its near roof corner, the chimney across the tracks and the spacing between the tanks. [KARTA 140143](https://www.foto.karta.org.pl/nasze-zbiory/kolekcje/ok_0260_kleeberg_piotr,140143,zdjecie.html), A1114, A1450, UA0316e and UR_smolensk9_04 are one exposure. The burnt wagon, stack of long beams and nearest turret align. The bare deck in A1447, gap ahead of the tank in A1448, diagonal framing through the open wagon in A1449 and the wheels on the left in A1451 distinguish the other photographs. Compare [P642059](https://pastvu.com/p/642059) and [P643661](https://pastvu.com/p/643661) separately.

The [freight model](freight.py) fits 56 marks across five eastward views. UR_smolensk_56 looks almost due east at 92°, UR_smolensk_57 at 54° and P359645 at 45°. Moving the line of track north changes the two [square](https://ok.ru/starysmole/album/55424682033177/858499040537) [views](https://ok.ru/starysmole/album/55424682033177/858499038745) by about 17 m. Forcing both squares onto the same camera increases the cost from 33.3 to 40.0 and requires a relative shift of 558 px on 536 px crops. They might be non-overlapping sections of a much broader print. Inspect an uncropped version before treating their independence as secure.

The churches on the **left** of [P694326](https://pastvu.com/p/694326) and A1399 show the opposite view, westward toward the station. A1360 shows the side of the bridge and Cathedral Hill. A single train can therefore occur in both directions. The fit gives no reason to reverse the two groups.

## Reproduce

Run from the repository root with NumPy and SciPy installed. [Geometry and units](README.md#reproduce-the-test) are shared with the station model. All scripts work offline with text measurements.

```sh
python3 base/methods/station/gable.py
python3 base/methods/station/gorodyanka.py
python3 base/methods/station/steps.py
python3 base/methods/station/tracks.py
python3 base/methods/station/freight.py
```

Look up non-PastVu codes in [publications.csv](../../publications.csv) or [overlap.csv](../../overlap.csv). HC025 and HC028 correspond to [P356159](https://pastvu.com/p/356159) and [P356160](https://pastvu.com/p/356160). Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
