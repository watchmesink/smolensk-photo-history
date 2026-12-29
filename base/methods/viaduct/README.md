# Four views from Pyatnitsky viaduct

[The 1941 control](https://pastvu.com/p/643661) shows a narrow chimney just to the **right** of the cathedral. In [one of the new views](https://ok.ru/starysmole/album/55583787778073/863581144345) the chimney has moved to the **left** of the cathedral. The near gable has crossed the center of the image. Moving south along the viaduct produces this change in alignment.

The [view from the air](https://pastvu.com/p/780821) shows where the trusses stood above the tracks. Compare the upper lattice members in [this view through the truss](https://ok.ru/starysmole/album/55583787778073/863581145625) with [the entrance](https://pastvu.com/p/307054) and [the view along the bridge](https://pastvu.com/p/935599). For the river crossing once equipped with similar overhead bracing, see [Dzerzhinsky Bridge](https://pastvu.com/p/378085). The buildings below the cathedral and the steelwork distinguish these sites.

## Reproduction

Run from the root with NumPy and SciPy installed. The [calculation](reproduce.py) uses 38 marks on five views and the [shared projection routine](../station/geometry.py). All inputs are numbers. It uses no files from the original collections.

```sh
python3 base/methods/viaduct/reproduce.py
```

| View | East, m | North, m | Bearing | Marks |
|---|---:|---:|---:|---:|
| [P643661](https://pastvu.com/p/643661) | −396 | 851 | 140° | 7 |
| [A1444](https://ok.ru/starysmole/album/55583787778073/863581145625) | −394 | 821 | 137° | 4 |
| [A1472](https://ok.ru/starysmole/album/55583787778073/863581144345) | −387 | 803 | 150° | 8 |
| [A1475, fourth attachment](https://smolbattle.ru/threads/г-Смоленск-и-Смоленская-область-1941-1943гг.259/page-6#post-257137) | −381 | 762 | 138° | 10 |
| [A0156, exhibition print](https://rossaprimavera.ru/article/9f344727) | −386 | 767 | 128° | 9 |

The origin is 54.79° N, 32.05° E. Bearings increase clockwise from north. We use the [modern road](https://www.openstreetmap.org/way/78353599) and [its approach](https://www.openstreetmap.org/way/103281462) to approximate the old alignment. The [cathedral](https://www.openstreetmap.org/way/114517932) and [bell tower](https://www.openstreetmap.org/way/98240595) provide distant controls. Coordinates of the former industrial buildings are estimated together with the camera poses. In the 536-pixel-wide working views, H and E mark the central cupola and eaves, B the bell tower, P the narrow stack, T the tall gable with an arched opening, G and Q the lower gables and N a ruined chimney in front. A zero suffix marks the foot of a feature.

These positions are conditional on the viaduct hypothesis. Moving its assumed axis east or west by 14 m shifts the results by about 13 m. Omitting the stack changes A1444 by about 11 m. The model alone could miss a common offset. All four new views use the 50 m band.

## Reprints and dates

The shadow of a small rooftop structure crosses the wall by the low windows in A0156. It is also present in the exhibition print, a reproduction photographed at an angle. A1475 has a different shadow and a different alignment of the near chimney. We count two exposures for those three publications.

The [exhibition report](https://rossaprimavera.ru/article/9f344727) dates its view to **autumn 1943**. The [Smolensk museum](https://www.smolensk-museum.ru/afisha/virtualnie-vistavki/smolensk/) reports that the viaduct was destroyed before liberation. The camera height fits the viaduct, but we have no dated negative or proof of exactly which parts were accessible afterward. We retain **1941–1943** as an approximate range. A contemporary publication or the negative register could settle the date.
