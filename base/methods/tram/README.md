# Two exposures along the tram line on Pokrovskaya Hill

See also [the 1901–1943 album review](early/), [Dorokhov and the 1910 accident](dorokhov.md), [the postwar album](postwar/) and [1970s track and vehicle comparisons](seventies/comparisons.md).

Both 1941 views show a burnt row of houses on 12 Let Oktyabrya Street. The road falls toward the river. Six chimney tops can be followed across both prints. The cathedral and its belfry are much farther away. Their shift relative to the chimneys helps position the photographer along the tracks.

| Bridgeman record | What distinguishes this view | East, north in metres | Bearing | Shift when the substation is omitted |
| --- | --- | --- | --- | --- |
| [3670221](https://www.bridgemanimages.com/de/noartistknown/smolensk-after-being-taken-by-the-wehrmacht-1941-b-w-photo/black-and-white-photograph/asset/3670221) | Two cars, cathedral close to the leftmost pair of chimneys | −363, 1393 | 164° | 3 m |
| [3670194](https://www.bridgemanimages.com/en/noartistknown/smolensk-after-being-taken-by-the-germans-1941-b-w-photo/black-and-white-photograph/asset/3670194) | A truck and the substation, cathedral left of the chimney row | −386, 1469 | 162° | 27 m |

Compare the turn of the tracks on [PastVu 2551628](https://pastvu.com/p/2551628), [2551630](https://pastvu.com/p/2551630) and [1253876](https://pastvu.com/p/1253876). The upstream view [2555279](https://pastvu.com/p/2555279) helps locate the building at the top of the hill. The fit also uses other views listed by ID in [the catalog](../../photos.csv). A shared facade cannot establish an exposure match. The vehicles, the changing spacing between the chimneys and the cathedral silhouette distinguish these two frames.

## Reproduce the estimate

Run from the repository root with NumPy and SciPy installed.

```sh
python3 base/methods/tram/cameras.py
```

[The script](cameras.py) uses recorded point measurements only. The first two numbers after each ID give the width and height in pixels of the reference print used for the measurements. The origin is at the top left. The labels `c0` to `c5` follow the chimneys from left to right. `T` and `T0` locate the top and lower part of the cathedral. `L` is the belfry. `SA`, `SA0` and `SX` trace the substation. A third number after a point increases its assumed uncertainty. The local map origin is 54.79° N, 32.05° E. Divide east by 64,327.93 and north by 111,319.66 to recover the offsets in degrees.

The fit puts the cameras about 79 m apart. Both pins are estimates in the 50 m band. The sensitivity table reports how much each camera moves when observations or assumptions change. In particular, the second camera depends on the substation identification. One of its roof points misses by about 21 pixels on a 708-pixel-wide reference. A different identification of that roof or an independently located print could change the result. The bands are working estimates of precision.

## Two photographs already on PastVu

The [traffic at the square](https://www.bridgemanimages.com/en/noartistknown/smolensk-after-being-taken-by-the-wehrmacht-1941-b-w-photo/black-and-white-photograph/asset/3670213) repeats [2061410](https://pastvu.com/p/2061410). The same vehicles pass the signposts as pedestrians cross the street. The [column of prisoners](https://www.bridgemanimages.com/en/noartistknown/soviet-prisoners-of-war-in-smolensk-1941-b-w-photo/black-and-white-photograph/asset/3670237) repeats [2067604](https://pastvu.com/p/2067604). Compare the two figures at the windows and the people behind the pole. Both pairs appear in the [overlap table](../../overlap.csv).
