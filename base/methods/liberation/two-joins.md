# Two November negatives and two September reproductions

## A view of the ruins beside the former synagogue

**One additional exposure.** [RGAKFD 0-257016-б](https://photo.rgakfd.ru/photo/267508) shows foundations, steps, trees and chimneys. The broader [Smolensk University reproduction](https://ok.ru/smolenskgu/album/55785048375320/875462684440) includes a narrow strip at the right that the archive preview cuts off. This strip joins the left margin of [another reproduction](https://ok.ru/smolenskgu/album/55785048375320/875462680344) in the same album. Look for the two chimney heads, the small pair of flues farther back, the broken wall, the folded sheet at ground level and marks in the road. They move together. The second view contains the side wall and twin towers of the Pyatnadtsaty cinema, formerly the Choral Synagogue. It matches [0-257016-а](https://photo.rgakfd.ru/photo/267504) and [PastVu 246695](https://pastvu.com/p/246695).

The two archive descriptions name Leonid Andreyevich Velikzhanin and give November 1943. The left view also appears in [a second album](https://ok.ru/starysmole/album/55532987940889/863581573401). We grouped these three publications under R267508. The archive suffixes alone would be insufficient to establish separate exposures.

### Reproduce the join

Run `python3 base/methods/liberation/cinema.py` with NumPy and SciPy installed. [The inputs](cinema-ties.csv) are pixel positions measured from the top left on 638-pixel-wide grids. The file gives both heights. We used the same SIFT and geometric tests as in [the earlier comparison](README.md) with a 12-pixel separation and up to 24 point pairs per comparison. Each row represents one location in two publications. There are no photographs in the data.

| Pair | Coverage and held-out error |
|---|---|
| O875462684440 and R267508 | The surviving central section aligns with a median projective error of 0.40 px. |
| O875462684440 and O863581573401 | A second reproduction of the left view. Median error 0.18 px. |
| O875462680344 and R267504 | The right section has a median error of 0.53 px. |
| O875462680344 and P246695 | Matches span 586 px of width. Median error 0.23 px. |
| O875462684440 and O875462680344 | Only a narrow band near the right edge, x = 522–613 in the first view. A projective transformation predicts a withheld point to a median 0.32 px. The 90th percentile improves from 2.57 px with an affine transform to 0.91 px. |
| O875462684440 and P246695 | The overlap also survives directly in the PastVu version, x = 533–612 in the university copy. Median error 0.45 px. |

The perspective change across the overlap, two archive records, different scenes at the two centers and agreement of nearby and distant marks support a camera turn. A common origin is an approximation. The fit allows for tilt, roll, principal point and modest differences in published scale. We used the [surviving footprint](https://www.openstreetmap.org/way/99250349) as a plan reference, the [prewar corner](https://pastvu.com/p/1395420) and [wartime entrances](https://pastvu.com/p/287923) for orientation. The 26 m frontage and 18.3 m corner height are estimates from earlier views. The building was altered. Coordinates are metres east and north from 54.79° N, 32.05° E. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

The two wider views give bearings of 266.6° and 305.9°, a 39.3° turn. Varying the focal-length priors, wall length or selected half of the tie points gives 38.8–40.0°. Transferring the **archive crop centers** gives about 263° and 310°. The [estimated position](https://www.openstreetmap.org/?mlat=54.779598&mlon=32.059187#map=18/54.779598/32.059187) is about 65 m east of the PastVu pin for the right frame. We leave that source coordinate intact. The unknown extent of the historic rear wall, crop offsets and the assumption of a single camera position justify the broad 100 m band. The calculation does not establish a specific doorway.

## Pochtamtskaya Street and the cathedral

[PastVu 1333444](https://pastvu.com/p/1333444) credits Vasily Arkashev and cites [КГОМ1-9725/79, ФН-5509](https://goskatalog.ru/portal/#/collections?id=28837467), a 30 × 70 cm panorama. It also mentions [СОМ 6031/46](https://goskatalog.ru/portal/#/collections?id=29590896), an 11 × 14 cm view of the destroyed telegraph. We tested the two sides of the available image separately.

Run `python3 base/methods/liberation/telegraph.py` with NumPy. The script reuses the 30 existing measurements in [ties.csv](ties.csv). On the 405-pixel reference, 202.5 divides the two test regions. This is a geometric split only. The physical join in the original print has not been measured. Each side is fitted separately and each point predicted in turn. Edge estimates use the whole-image fit at half the height of each copy.

| Copy | Left and right median errors, affine | Estimated horizontal extent on the 405 px grid |
|---|---|---|
| [O5375367653657](https://ok.ru/starysmole/album/885092593689/5375367653657) | 0.56 px on 9 points, 0.56 px on 5 | x ≈ 98–307. The square copy takes the center, including rubble, the gable and the cathedral. |
| [UO244_87a](https://ok.ru/starysmole/album/55583712149529/863581359897) | 0.75 px on 10 points, 0.39 px on 6 | x ≈ 25–525. It extends an estimated 120 px past the right edge. The row of chimneys and a second gable continue to the right. |

Both include material on **both** sides of the reference midpoint. Neither establishes which part is on СОМ 6031/46. The separate [November view by Leonid Velikzhanin](https://photo.rgakfd.ru/photo/256762) centers the remains of the telegraph, with the upper storey open and beams exposed. The wall and neighboring roofs shift relative to each other. It stays separate from the September view. The [intact prewar building](https://pastvu.com/p/1134572) in СОМ 13765/37 and [the occupation view](https://pastvu.com/p/796684) locate that corner. See [the inventory crosswalk](survey.md) for the other prints.
