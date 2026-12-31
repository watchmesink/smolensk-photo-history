# Bubleika through a ruin

**Two exposures.** The October 1943 [RGAKFD print 0-154718](https://photo.rgakfd.ru/photo/264316) and [the museum view on PastVu](https://pastvu.com/p/1418407) contain the same chimney stacks, broken doorway and tower. The tree in front of them shifts substantially. The catalog places the RGAKFD camera near **54.77966, 32.04277**, looking northwest from the north side of Dzerzhinskogo Street, with a **50 m search radius**. The second view has its own uncertain date in *Krai Smolensky*, 2018, no. 9. The archive date applies only to the first.

## Check for a crop or reversal

Run `python3 base/methods/west-wall/reproduce.py` from the repository root with NumPy and SciPy installed. [The inputs](reproduce.py) are point readings on two 600-pixel-wide reference displays. The smaller file is only 246 pixels wide in the [camera fit](bubleika.py). Rescaling adds no detail.

First register the two views with translation, uniform scale and rotation. Use five corners and openings of the tower, then six features of the brickwork. Check each fit with the horizontal axis reversed. The last column compares three points along the right edge of the large diagonal limb with the corresponding edge in the second photograph.

| Features fitted | RMS in pixels | Reflected RMS | Horizontal discrepancy at the branch |
|---|---:|---:|---:|
| Tower | 2.8 | 26.9 | 98–113 px |
| House and chimneys | 4.7 | 32.8 | 55–82 px |
| Both sets | 10.7 | 37.1 | 77–101 px |

The near branch shifts much more than either group of masonry features. A simple change of crop or a reversed reproduction cannot account for this. Compare the overlap of the stack and branch on the left. The sheets or debris in the opening may have moved, so they were excluded from the fit.

## Where did the photographer stand?

[The tower model](bubleika.py) uses 171 measurements in 11 views. It fits the camera positions along with the building dimensions. A, B and C mark consecutive upper corners. The five small slots are s0 through s4. K marks the gate to the northwest and G the round tower to the southeast. The metric origin is 54.79° N, 32.05° E. East and north are positive.

* The footprints of [Bubleika](https://www.openstreetmap.org/way/98345067), [Kopytenskaya](https://www.openstreetmap.org/way/98345068) and [Gromovaya](https://www.openstreetmap.org/way/98345083) constrain scale and alignment.
* Three comparison images use versions of the [early view towards the gate](https://pastvu.com/p/2353239), [view towards Gromovaya](https://pastvu.com/p/171632) and [close view of Bubleika](https://pastvu.com/p/468430). The respective working copies are [item 4](https://humus.livejournal.com/5190658.html), [item 26](https://humus.livejournal.com/3453687.html) and [item 4](https://humus.livejournal.com/5176528.html). They enter once each.
* [The postcard with the tower cropped](https://ok.ru/smolenskgu/album/55671117905944/907472890392), [the moat](https://pastvu.com/p/431063), [the gate](https://pastvu.com/p/468434), [the wall](https://pastvu.com/p/468432), [the partly filled moat](https://pastvu.com/p/2061291) and [the tree-lined path](https://pastvu.com/p/1018695) give six more viewpoints.

The independent street check uses [the wartime corner building on page 371](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=371) and [a second photograph](https://pastvu.com/p/473434). [The building fit](building.py) assumes that today's [13A](https://www.openstreetmap.org/way/98350788) and [13](https://www.openstreetmap.org/way/109930772) approximately follow the original wings. The rounded balcony and five vertical window axes constrain the two cameras. Intersect rays through visible tree and pole bases with a level plane. Measure perpendicular to the local stretch of [the modern road](https://www.openstreetmap.org/way/469410339) from (−503.7, −1146.7) to (−372.4, −1209.2).

The estimated medians are **14.8 and 12.0 m south** of the centerline. Varying ground height by 0.5 m moves the estimates to 8.1–18.2 m. Dropping the distant ends of both wings gives 18.3 and 16.5 m on level ground. The **northern** row in 1943 is unknown. A roughly symmetric street supplies a working assumption of 12 m north with a loose 5 m scale. The solver allows for a shared offset and proximity of the two photographers.

| Assumption | Estimated east, north in m | Bearing | Shift from reference | Long-axis standard deviation |
|---|---|---:|---:|---:|
| 12 m north | −465.4, −1151.0 | 328.5° | 0 m | 10.1 m |
| Street center | −458.6, −1165.7 | 329.3° | 16.2 m | 10.8 m |
| 6 m north | −462.0, −1158.2 | 328.9° | 8.0 m | 10.5 m |
| 18 m north | −468.8, −1143.9 | 328.1° | 7.8 m | 9.8 m |
| Remove street constraint | −466.6, −1148.5 | 328.3° | 2.7 m | 18.2 m |
| Remove street and proximity constraints | −467.5, −1145.8 | 328.1° | 5.6 m | 23.5 m |

These deviations depend on the assumed ground, optics and tower shape. The map rounds the bearing to 330°. A survey of the northern curb could improve the position. [СОМ 13765/28](https://goskatalog.ru/portal/#/collections?id=23355311) also describes a ruin with Bubleika beyond it. The catalog entry alone cannot distinguish the two exposures or establish a third.

## A later check on the western wall

[СМЗ КП 37179/10](https://goskatalog.ru/portal/#/collections?id=10258137) describes the gate, curtain and dry moat before restoration in the 1950s. [The rest of the 42-print series](series.md) supplies comparisons around the wall. The two images from 1943 remain independent of this later record.
