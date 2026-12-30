# Two cameras and three groups of vehicles in 1941

The [archived episodes](https://web.archive.org/web/20130726180302/http://rkka.pskov.ru/Smolensk/smolensk_02.htm) attribute photographs to Smolensk with varying degrees of certainty. The order of files can be misleading. The [publication index](../../publications.csv) links the album numbers here to their original posts. The two camera estimates replace provisional scene markers. The exposure count stays the same.

## A1359 and the tower at the right edge

A1359 also appears as `smolensk_52`, the last view in [episode 2](https://web.archive.org/web/20130726180302/http://rkka.pskov.ru/Smolensk/smolensk_02.htm). Above the truck at the very right of the print, look beyond the house chimneys. Two tall panels meet on a projecting vertical corner with a narrower square storey above. Compare [the chemical tower](https://pastvu.com/p/303512), [the view across the mill](https://pastvu.com/p/780820) and [the opposite bank](https://pastvu.com/p/303511). The tower still has a [mapped footprint](https://www.openstreetmap.org/way/907664624).

Test the [eastern vehicle by the chimney](https://pastvu.com/p/308193) against the [western one near the arcaded frontage](https://pastvu.com/p/1198284). Use [the western street view](https://pastvu.com/p/261934) and [the western close-up](https://pastvu.com/p/288777) to identify the three narrow arched openings. None can be identified securely in the damaged walls of A1359. There is also no clear match between the paired gables in `smolensk_37` and the ruins. A0942 and `UR_smolensk_36` retain scene pins.

The model in [tower.py](tower.py) uses a 958 × 621 measurement grid, four vehicle marks, the opposite kerb and the outer corners of the two upper tiers. The vehicle marks are the near and far front idlers, the rear wheel and the turret roof. The 5.1 m separation of wheel centres, heights, 13.25 m upper shaft width and 42 m tower height are estimates. The sensitivity runs vary the length, shaft width, tower height and angular assumptions. Directions are clockwise from north. Local points are metres east and north from 54.79° N, 32.05° E.

Both models fit the input points almost equally well. Two checks use features left out of the fit.

| Assumed vehicle centre | Camera in metres | Bearing | Projected near tower corner, cap and shaft x | Approximate projection of a high point of the church |
|---|---|---:|---|---|
| East (124, 294) | (109, 265) | 21° | 924, 923 | Outside on the left |
| West (21, 285) | (−6, 252) | 34° | 928, 927 | (565, 76) |

The near corner is around columns 923–926. The western solution also puts [Lower St Nicholas](https://pastvu.com/p/407362) behind the gabled ruins. A point 16 m above street level near the [main volume](https://www.openstreetmap.org/way/236241810) would project into clear sky. Its actual wartime height matters. A lower remnant could be hidden there.

We prefer the eastern tank. The difference in corner position is only about two pixels on the available 500-pixel print. The narrower top, the shaft and their plotted locations share the same source. The 130 m search radius includes the competing camera. We do not infer a date within 1941–43 from the amount of damage.

## A1441 and the direction of the rail curve

In A1441 two men stand in the open frame of a burnt wagon. The steep bank is on the left. The photographer stands on the adjacent track. On [the view across the highway](https://pastvu.com/p/377313), A1434 and A1345, the end of the line of open frames lies on the river side, close in bearing to the cathedral. Compare [the bend in the Dnieper](https://pastvu.com/p/875151), [the embankment](https://pastvu.com/p/359729) and [the view from the high side](https://pastvu.com/p/529247).

[The track test](curve.py) measures both rail heads at ten heights in a 790 × 516 grid. Use a constant 1.54 m between the marks, allow the camera to move across the track, and fit elevation, orientation and focal length. Positive curvature bends to the right in the direction of sight.

| Model | RMS horizontal error across 20 marks |
|---|---:|
| Two independent straight lines | 10.75 px |
| Left turn of radius 827 m, fitted camera | 12.94 px |
| Right turn of radius 827 m, fitted camera | 0.66 px |
| Right turn of radius 1,000 m, fitted camera | 0.67 px |

The right bend survives dropping the two most distant pairs. Its radius varies substantially with focal length. A circle fitted to nine points of the [modern southern line](https://www.openstreetmap.org/way/23255433) gives 827 m. Traffic towards the station rounds this bend to the right, with the bank on the left. A camera near (−2,742, 786) looks about 14° to the right of the 67° tangent. We use 81° and a 250 m search radius. The camera could move along the bend and the wartime track could have had a different alignment. Neither the curve nor the exposed ribs identify a particular wagon.

## Keep the road groups separate

| Source | Check | Decision |
|---|---|---|
| A1434, A1345, A1435, A1356 and [377313](https://pastvu.com/p/377313) | On the river side of the road, the nearer vehicle has exposed wheels and two raised lids. A tall paired support is past the second vehicle towards town. A1435 shows a broad rear plate with chalk marks and visible tracks. A1356 shows almost bare wheels and a fitting projecting above the turret. | Keep four photographs. Use the wagon frames and skyline to establish the road. |
| A1436, A1439, A1437 | A1436 and A1439 share the detached plate with a rectangular cutout and the same wheel positions. In A1436 the two legs of a pole rise past the turret. In A1437 the track is on the left, the bank on the right, and trucks partly hide the road. | The first two support one vehicle from different angles. A1437 gives no clear matching plate. Keep three scene pins. |
| [Episode 16](https://web.archive.org/web/20130726180302/http://rkka.pskov.ru/Smolensk/smolensk_16.htm) | From `_04` follow the tilted tractor, the leaning tank and the more upright vehicle below the road. In `_02` the tractor falls outside the frame. In `_03` the upright vehicle is nearest and the bank changes sides. The vehicle in `_05` has tracks and small wheels. The text about a BT-7 with tracks removed sits between `_05` and `_06`. | Five scene pins near the crossing proposed by the authors. Keep the two roadside groups separate. Neither the height of the road nor the order of vehicles supports equating them. They may belong to a larger event. |
| [Episode 7](https://web.archive.org/web/20130726180302/http://rkka.pskov.ru/Smolensk/smolensk_07.htm) | `_34` and `_35` show the same person and front of the vehicle at different scales. In `7_01` the two tall dark-topped uprights on the bank shift relative to the turret. The [Frunze vehicle](https://pastvu.com/p/307051), A1389 and A0708 show a low masonry edge, trees across the road and a downhill skyline. The [Bolshaya Sovetskaya vehicle](https://pastvu.com/p/402005) has a different chassis. | Two bank views remain unplaced. Neither the fence nor the raised bank can be matched confidently. `smolensk16_01` occurs in episode 7 despite its number. |

## Run the checks

From the repository root with [NumPy and SciPy](README.md#reproduce-the-test) installed, run the following. Both scripts operate offline.

```sh
python3 base/methods/station/tower.py
python3 base/methods/station/curve.py
```

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The approximate points and sensitivity runs are included in the scripts.
