# Which side of the railway?

The skyline puts three photographs north of the river facing Cathedral Hill. A fourth, A0445, looks back toward the mill and the hills on the north bank. The freight yard and mill have different towers.

| Record | Estimated camera area | Bearing | Search radius |
|---|---|---:|---:|
| A0139 | Freight yard west of Vozdvizhensky viaduct | 205° | 150 m |
| A0144 | Foot of Pokrovskaya Hill near Vitebskoye Highway | 152° | 250 m |
| [A0275, second attachment](https://smolbattle.ru/threads/г-Смоленск-и-Смоленская-область-1941-1943гг.259/page-6#post-209595) | Above the same approach | 154° | 250 m |
| A0445 | Northeast side of Cathedral Hill | 8° | 200 m |

A [joint test with A0727](../ashes/#the-freight-yard) places A0139 about 20 m east of the estimate from the six views below. The heading and search radius hold. The catalog uses the joint result.

Use the IDs to find the prints in [publications.csv](../../publications.csv). The dates come from the wartime album. The second publication of A0275 is filed with the same photograph.

## Distinguishing the photographs

- A0139 shows the round tank behind the uprights of a freight wagon. Compare the narrow openings under its rim, the two tiers of windows and the ledge between them with the [1907 view of the Ryazan–Ural Railway](https://pastvu.com/p/175224). The earlier print looks southeast toward [Veselukha Tower](https://www.openstreetmap.org/way/99413191) and the lost Church of the Holy Spirit. The wartime frame looks southwest toward [the cathedral](https://www.openstreetmap.org/way/114517932) and its [bell tower](https://www.openstreetmap.org/way/98240595). The block on the distant skyline may be [the Commune House](https://www.openstreetmap.org/way/98366261). Its identification is optional in the calculation.
- In A0144 a gable with a chimney stands above the low wall on the left. [Another look at the ruin](https://pastvu.com/p/697216) shows more of that wall, and the roofs across the tracks have shifted relative to the chimney. In A0275 a train runs along the fence. Compare the gables under the skyline in [this view from the slope](https://pastvu.com/p/875154). The positions of the poles relative to the domes differ. These comparisons help with the neighborhood. They leave the side street and yard open.
- In A0445 the [square tower](https://www.openstreetmap.org/way/907664624) rises behind long workshop roofs. Compare [a view of the stepped top](https://pastvu.com/p/780820), [the view from the other side](https://pastvu.com/p/974203) and [the same skyline from closer to the Dnieper](https://pastvu.com/p/303511). The last view has an industrial roof in front. A0445 shows isolated chimneys at burned houses. The spacing between the mill tower and the thin structure on the ridge differs, even after allowing for the size of the tower in each print.

## How to check the estimates

Run from the root with NumPy and SciPy installed. Both scripts use the [shared camera projection](../station/geometry.py) and only the measurements included here.

```sh
python3 base/methods/railway-views/yard.py
python3 base/methods/railway-views/mill.py
```

The local origin is 54.79° N, 32.05° E. Distances are meters east and north. Each mark gives horizontal and vertical pixel coordinates measured from the upper left and an optional uncertainty multiplier. The dimensions are those of working reproductions. For the 1907 print use the version in [the railway album](https://humus.livejournal.com/5207856.html), number 22 in our sequence, at 715 × 448. For P303511 the measurements use the tilted reprint A0166 at 620 × 367. Other scans may be rotated or cropped.

The [yard calculation](yard.py) uses 62 marks on six views. The round tank shape and [east wall](https://www.openstreetmap.org/way/99413083) constrain two of them. Suppressing the distant block moves A0139 by about 43 m. Suppressing the water tower measurements moves it by 34 m. The two western views rely much more on the assumed ground, approximate street and the [group of churches to the east](https://www.openstreetmap.org/way/99250460). The railway, fence and group of gables are necessary independent checks. The positions in the table are deliberately coarse.

The [mill calculation](mill.py) tests the roof lines against the [surviving factory footprint](https://www.openstreetmap.org/way/114015377). The location of the far tower and the dimensions of former workshops are uncertain. The fit favors an unexpectedly high camera. Constraining the height to about 41 m above the site shifts the estimate by about 28 m, while a longer workshop shifts it by about 66 m. These results support the general slope and direction. An exact yard, floor or tree would require additional evidence.
