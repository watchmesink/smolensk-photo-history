# Where did the photographers stand?

Three wide views show why the direction of a photograph is sometimes easier to estimate than its exact location. The [offline calculation](reproduce.py) uses only the measurements below, with NumPy and SciPy. Run it from the repository root.

```sh
python3 base/methods/panoramas/reproduce.py sadki --leave-one-out
python3 base/methods/panoramas/reproduce.py rachevka --leave-one-out
python3 base/methods/panoramas/reproduce.py kazanskaya --detail
python3 base/methods/panoramas/reproduce.py kazanskaya --omit bakunina5 przhevalskogo6 bakunina10
```

## Sadki in 1941

The [railway series by E. Drig and mefody, episode 14](https://web.archive.org/web/20130726180302/http://rkka.pskov.ru/Smolensk/smolensk_14.htm) connects a freight train with the warehouses near the Church of the Exaltation of the Cross. The map in the article marks a train. Where did the photographer take the second picture, `smolensk14_02` (catalog A1397)?

From the position of the train the church would be well to the left of the cathedral. In A1397 the two are close together, and the church is on the right. Compare the [church from the tracks](https://pastvu.com/p/1594443), [its location by the viaduct](https://pastvu.com/p/175227) and [the towers from the river](https://pastvu.com/p/1444996). Look for the warehouse roof and track alignment when checking other versions.

| Proposed landmark from left to right | Horizontal position on a 491-unit copy | Solver label |
|---|---:|---|
| [Zaaltarnaya Tower](https://www.openstreetmap.org/way/99413162) | 67 | zaaltarnaya |
| [Avraamievskaya Gate](https://www.openstreetmap.org/way/78392612) | 93 | avraamievskaya |
| [Oryol Tower](https://www.openstreetmap.org/way/99413083) | 111 | oryol |
| [Veselukha Tower](https://www.openstreetmap.org/way/99413191) | 190 | veselukha |
| [Dormition Cathedral](https://www.openstreetmap.org/way/114517932) | 405 | cathedral |
| [Church of the Exaltation of the Cross](https://www.openstreetmap.org/way/102962024), dome | 437 | holy_cross |
| Bell tower at the west end of the same building | 454 | belfry |

The angular model gives **212.5°** and the perspective model **212.4°**. Both put the camera close to the northern edge of the railway. The catalog pin is [on the slope by the Moscow road](https://www.openstreetmap.org/?mlat=54.799495&mlon=32.073815#map=17/54.799495/32.073815), about 30 m to the northeast of the raw estimates, to account for the elevated view over the tracks. The bearing is rounded to 213°. The 150 m radius allows for uncertain tower identifications and the position of the road on the slope.

The three leftmost landmarks are small. To test the result without them, try `python3 base/methods/panoramas/reproduce.py sadki --omit zaaltarnaya avraamievskaya`. The estimates shift southwest by roughly 20–40 m. Omitting Oryol as well leaves four observations for four variables. Either model can then fit the points exactly, so a zero residual gives no independent check. The other two exposures A1396 and A0149 have different positions and are not part of this fit.

## Rachevka in the 1960s

[O905191014424](https://ok.ru/smolenskgu/album/55127729963032/905191014424) looks across the ravine at the eastern wall. The caption dates it to the 1960s and questions the attribution to A. G. Liepiņš. The [1968 view on PastVu](https://pastvu.com/p/317675) shows a different alignment. Compare the separation between the church and the cathedral. In the 1968 view the visible part of the cathedral reaches the right edge and the church stands above a bend in the wall. In the wide panorama the church sits immediately to the left of the square tower.

| Feature from left to right | Horizontal position on a 500-unit copy | Solver label |
|---|---:|---|
| [Oryol Tower](https://www.openstreetmap.org/way/99413083) | 52 | oryol |
| [TV mast](https://www.openstreetmap.org/node/1137774559) | 104 | mast |
| [St George’s Church on Furmanova Street](https://www.openstreetmap.org/way/99250382) | 178 | george |
| [Pozdnyakova Tower](https://www.openstreetmap.org/way/78392602) | 197 | pozdnyakova |
| [Dormition Cathedral](https://www.openstreetmap.org/way/114517932) | 280 | cathedral |
| [Veselukha Tower](https://www.openstreetmap.org/way/99413191) | 353 | veselukha |

Both projections give **264°** from [the slope near Perekopny Lane](https://www.openstreetmap.org/?mlat=54.789326&mlon=32.073784#map=16/54.789326/32.073784). The solutions differ by 18 m. Without the mast the difference rises to 106 m. Omitting the cathedral produces bearings as high as 265.3°. We keep an approximate 150 m radius.

## Kazanskaya Hill in 1953

[RGAKFD 0-371963](https://photo.rgakfd.ru/photo/784470) describes two negatives. There is also a [local publication naming the hill](https://ok.ru/smolenskgu/album/55084675825688/878256235288). The long and short buildings along the waterfront alternate. Their relative widths and the order of their rooflines help identify the group. Compare [the view from the bridge](https://pastvu.com/p/771438), the [linen mill housing on Bakunina Street](https://pastvu.com/p/352429) and the [corner on Przhevalskogo Street](https://pastvu.com/p/1532814).

| Approximate building center | Horizontal position on the combined 600-unit copy | Solver label |
|---|---:|---|
| [5 Bolshaya Krasnoflotskaya](https://www.openstreetmap.org/way/98643197) | 84 | river5 |
| [7 Bolshaya Krasnoflotskaya](https://www.openstreetmap.org/way/237967387) | 232 | river7 |
| [9 Bolshaya Krasnoflotskaya](https://www.openstreetmap.org/way/98643143) | 380 | river9 |
| [11 Bolshaya Krasnoflotskaya](https://www.openstreetmap.org/way/237967229) | 529 | river11 |
| [10 Bakunina](https://www.openstreetmap.org/way/237967219) | 455 | bakunina10 |
| [6/25 Przhevalskogo](https://www.openstreetmap.org/way/98240645) | 30 | przhevalskogo6 |
| [5 Bakunina](https://www.openstreetmap.org/way/237967372) | 245 | bakunina5 |

The four waterfront houses alone give a misleadingly good fit. The two projections reach opposite limits of the assumed search area, 405 m apart in the north-south direction. Both have errors below 1.5 units. The three more distant identifications matter. They are hypotheses, especially the building at the left edge.

Using all seven points gives a [position on the right bank](https://www.openstreetmap.org/?mlat=54.794195&mlon=32.042290#map=16/54.794195/32.042290) and directions of **185°** for UFR784470a and **200°** for UFR784470b. Dropping one distant point at a time gives northings of 428–524 m. The catalog uses a 180 m radius. It does not identify a particular roof. An earlier print showing the seam, the industrial buildings or a different identification of the skyline could shift this estimate.

## How to challenge a result

The script estimates east and north in metres relative to 54.79° N, 32.05° E, bearing clockwise from north and horizontal scale. For each landmark it compares the observed horizontal position with either the angle from the centerline multiplied by the scale or the tangent of that angle multiplied by the scale. Bearings for the two negatives use the centers of the left and right halves. The original optical axes and cropping are unknown.

The search bounds, starting positions and landmark centers are in `GROUPS`. The residuals are measured horizontally from the left edge after the stated scaling. Small residuals can coexist with wrong landmarks, a shifted seam or an unstable location. The radii are working estimates. To test a different identification, change its coordinates and observation, rerun both fits, and report any change in the position and heading.

Reference geometry © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0.
