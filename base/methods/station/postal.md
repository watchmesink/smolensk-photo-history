# Winter mail at the western sidings

The seven photographs of the postal backlog on [page 5](https://www.nettephila.de/wp-content/uploads/2012/05/Feldpost01.pdf#page=5) and [page 6](https://www.nettephila.de/wp-content/uploads/2012/05/Feldpost01.pdf#page=6) of Helmut Veikes's publication are labeled Smolensk station, winter 1941/42. The next pair on page 6 concerns an airfield. We moved the seven winter records away from the passenger buildings, about 330 m west-southwest. The best-supported pin is [the western sidings by Kashena Street](https://www.openstreetmap.org/?mlat=54.796719&mlon=32.029791#map=17/54.796719/32.029791). The station remains the only location explicit in the source.

## A skyline visible above the sacks

Start with the fourth photograph on page 6, HV6_4. Above the column of people, the structure we had described as a station building resolves into the aligned church tops at Gorodyanka. Compare the [stair and belfry](https://pastvu.com/p/2526478). In the winter photograph, a cupola just to the left of the steeple nearly hides behind it. Farther right there are two tall chimneys and three lower ones. The [power station from the west](https://pastvu.com/p/307053) has this order. The order reverses in A1024 when seen from Sennaya Square.

[PastVu 1242385](https://pastvu.com/p/1242385) is an independent view with captured guns. The posts and braces of the long canopy recede on the left. Beyond the artillery, a sloping pole partly covers the steeple. Farther right the two-storey ruin repeats the projecting end, two close chimney pairs, low rectangular box near the middle of the roof and the taller flues toward the right. [P2664874](https://pastvu.com/p/2664874) is a higher view across the vehicles. Its belfry is cut at the top and the posts interrupt the skyline. We used it only as a check on the area. Neither print supplied a date for the mail photographs.

The order of the landmarks distinguishes two hypotheses. From the [passenger platform](platform.md), the belfry bears about 132° and the power station roughly 112°. The chimneys should appear to the left. From the inferred winter position the bearings are about 94° and 97°. The chimneys then appear to the right.

## Test and uncertainty

Run `python3 base/methods/station/postal.py` from the repository root with NumPy and SciPy installed. [The script](postal.py) reads only numeric observations. Coordinates are metres east and north from 54.79° N, 32.05° E. B and V are the belfry and adjacent cupola. F0–F4 are the five chimneys. W, W0 and C0–C6 are the nearer building and points along its roof. The 754 × 508 grid represents a working enlargement of the fourth winter photograph on page 6. The measurements have less precision than the pixel coordinates suggest.

The first fit uses both photographs. It estimates (−1300, 748) at 100° for HV6_4 and (−1252, 723) at 90° for P1242385. We leave the PastVu pin intact. Omitting the nearer building entirely gives (−1274, 746) for the winter camera. Raising the assumed chimney height to 53 m shifts the estimate 66 m. Moving the line of chimneys north or south by about 17 m shifts it up to 25 m.

An independent check holds the camera near four possible sites in turn and omits the nearer building and P1242385. The script starts from three angles at each position. The errors below are root mean square residuals per measured coordinate. The church and power station dimensions have the same priors in every run.

| Trial | East, north in m | Residual in px |
|---|---|---:|
| Passenger platform | −985, 852 | 9.46 |
| Northern tracks farther west | −1300, 859 | 2.12 |
| Western sidings by Kashena | −1300, 750 | 0.70 |
| Southern edge | −1250, 680 | 2.62 |

The western sidings have the best relative order and scale. The distances to the two neighboring trial locations remain small compared with the uncertainty. The [present sidings](https://www.openstreetmap.org/way/1220984404), [warehouse](https://www.openstreetmap.org/way/78390159), [church complex](https://www.openstreetmap.org/way/97886916) and [power station footprint](https://www.openstreetmap.org/way/236378612) orient the test. There is no assumption that a modern switch, building or track occupies its exact 1941 position. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

## Which pins can have bearings?

| Record | Treatment |
|---|---|
| HV6_4 | Skyline and canopy. Estimated camera at 100° with a 100 m band. |
| HV6_3 | Same canopy and nearly superimposed church tops in the gap between the wagon and sacks. Estimated 79° with a 150 m band. A single tower cannot fix the distance. |
| HV5_4 and HV5_5 | Same white building and uneven flue sequence. Estimates of 115° and 112° with 150 m bands. The two positions depend on the assumed proximity of the cameras. Allowing a 90 m spread and more freedom in focal length shifts the first by about 91 m and changes its bearing by 22°. |
| HV5_6 | Provisional site from the series. The truck, wagon roofs and single tall industrial chimney do not identify a direction. |
| HV6_1 and HV6_2 | Provisional site from the series. The passage between the train and the sacks continues across the pictures. Neither shows a second reliable landmark. |

The result addresses the freight platform option in [issue 17](https://github.com/watchmesink/smolensk-photo-history/issues/17). It does not settle the [south terminal length](README.md#interpretation). The [model railway discussion](https://scaletrainsclub.com/board/viewtopic.php?t=18240) describes discrepancies in the 1872 facade drawing and a possible 1875 album. We found no verified pair of dimensioned corners for the building in use in 1943. UFR267382a, UFR267382b, R339700 and R339808 keep their existing estimates.
