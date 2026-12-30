# Two views of Vitebskoye Highway west of Smolensk station

In [Amelin’s album](../../publications.csv), A1438 shows two abandoned tracked vehicles near a leaning telegraph pole. A1440 shows moving traffic, a fallen pole and wagons on the right. The most useful feature is a roofless building between the tracks. It has three upper openings on the long side, two at the end and a step in the parapet. Its apparent size increases in A1440 and its corner moves toward the distant cathedral domes.

We place the cameras about 56 m apart along the highway, looking east-southeast. **Both get a 100 m search radius.** The site is easier to recover than either camera position.

## Find the building from the river side

1. Start with the [reverse view](https://pastvu.com/p/512302). Look for the southern corners of the [Kalinin factory club](https://www.openstreetmap.org/way/78441890) uphill. Follow [Udarnikov Street](https://www.openstreetmap.org/way/114603104) from its bend to the highway. Compare the [station approach](https://pastvu.com/p/644510).
2. Locate the short building among the tracks relative to these landmarks. The calculation allows the camera position and height of the reverse view to vary. It gives the bend and the junction less weight than the corners. The historical road alignment is uncertain.
3. From the north side of the tracks, use the same roofline and the cathedral to fit the two album views. Check the [skyline from the railway](https://pastvu.com/p/644451). There are also [tracked vehicles farther east](https://pastvu.com/p/1763090). Their identity is an open question.

## Reproduce the estimate

Run `python3 base/methods/station/west.py` from the repository root with the [station dependencies](README.md#reproduce-the-test). [The script](west.py) contains the observations, crop sizes and weights. It uses no images. All positions are in metres east and north of 54.79° N, 32.05° E. Bearings are clockwise from true north.

The fitted centre of the building is (−1,829, 851), with a footprint of about 14.4 m by 7.6 m. The dimensions depend on assumptions about scale. Replacing the default assumptions with a shorter, lower structure or a longer, taller one gives these changes in horizontal camera position.

| View | East, north in metres | Bearing | Smaller building | Larger building | Omit cathedral | Omit reverse view |
|---|---:|---:|---:|---:|---:|---:|
| A1438 | −2,027, 904 | 119.3° | 62.5 m | 70.6 m | 27.3 m | 30.0 m |
| A1440 | −1,971, 902 | 110.3° | 52.6 m | 56.9 m | 15.7 m | 31.1 m |

An independent check uses rail edges held out of the fit. For level tracks running due east, the median absolute discrepancy in projected angle is 1.23° across eight segments in A1438 and 0.54° for the single clear segment in A1440. Several segments can belong to the same rail. This check supports the general direction. A period track plan with a dimensioned building would give a stronger test of scale. The radius is a working estimate.

## Another group farther west

A1345, A1434, A1435 and A1356 show damaged armour near open wagon frames. Compare [the road, telegraph poles and wagons](https://pastvu.com/p/377313), [the western approach](https://pastvu.com/p/875151) and [the track curve](https://pastvu.com/p/359729). A1345 also shows the cathedral far to the right of the frame.

A1436 and A1439 share a detached plate with a cutout by the wheels. A1437 has the bank on one side and a crossing on the other. A1441 shows burnt wagon frames near the curve. These four have **provisional scene pins**. They could be farther along the line. To test the grouping, compare the plate, wheel positions and order of the poles with wider views. Check whether the track really curves in the direction required by A1441. The identities of the vehicles in [episode 16](https://github.com/watchmesink/smolensk-photo-history/issues/32) remain open.
