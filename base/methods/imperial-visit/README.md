# From the imperial train to the parade ground

The [register](archive.csv) covers 18 items found by searching for the emperor within [Smolensk in the RGAKFD catalog](https://photo.rgakfd.ru/object/41524). Four were on PastVu. Fourteen were already in [our collection](../../photos.csv). We found no additional exposure in this pass. We did locate three previously unplaced PastVu cards. All three are site identifications. They do not establish camera positions.

## Which station?

The reception on 31 August 1912 (13 September Gregorian) took place on a special platform. A [study of the provincial records, p. 151](https://rsuh.ru/upload/main/vestnik/ifkv/archive/Regionalnaya_istoriya/%E2%84%96%209_2013.pdf#page=151) gives two pieces of evidence. In June, officials proposed a platform at Novo-Peterburgskaya Street because of the poor condition of the station. The account of the visit confirms that a guard met the train at the new platform at 2 pm. A [local history of the centenary](https://xn--80aba1abaoftjax8d.xn--p1ai/%D0%A1%D1%8E%D0%B6%D0%B5%D1%82%D1%8B/%D0%BE%D1%82%D0%B5%D1%87%D0%B5%D1%81%D1%82%D0%B2%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F-%D0%B2%D0%BE%D0%B9%D0%BD%D0%B0-2) names the Petersburg level crossing and describes its decorations. These accounts may share an underlying source.

The [crossing](https://www.openstreetmap.org/way/437357448) gives a provisional site on the alignment of the former [Novo-Peterburgskaya](https://pastvu.com/p/344996), now Novo-Leningradskaya. The carriage is independently visible on this street immediately south of the railway. We do not know how far the temporary deck extended along the tracks. The source pin on [P927880](https://pastvu.com/p/927880), a copy of [5-2449](https://photo.rgakfd.ru/photo/1242306), is about 950 m west near the main station. It remains unchanged in the snapshot. A plan showing the 1912 track and exit would help decide the exact position.

| Comparison | Observation |
| --- | --- |
| [P167594](https://pastvu.com/p/167594), [5-1690](https://photo.rgakfd.ru/photo/1319830), [local print](https://ok.ru/smolenskgu/album/55067737849880/975888803864) | The line of guards recedes to the left of the post. The carpet borders lead towards a garlanded pavilion. The boards and pavilion also appear in the [locomotive view](https://ok.ru/smolenskgu/album/55067737849880/976102119960). |
| [P167595](https://pastvu.com/p/167595), [5-1691](https://photo.rgakfd.ru/photo/1319834), [local print](https://ok.ru/smolenskgu/album/55067737849880/975888803608) | The train is on the left. Compare the nearest men, white rail and tree. The [photograph with the veiled woman](https://photo.rgakfd.ru/photo/1242304) has a different group and spacing. |
| [5-1687](https://photo.rgakfd.ru/photo/1319812) and [5-1689](https://photo.rgakfd.ru/photo/1319818) | The first looks back along the deck. The second looks towards the decorated exit. The position of the horses and a passerby distinguish the carriage from 5-2449. |
| [Delegation 1](https://ok.ru/smolenskgu/album/55067737849880/976102119192) and [delegation 2](https://ok.ru/smolenskgu/album/55067737849880/976102118936) | Compare the embroidered towel and the gap beside the officer. These are successive moments. |

## The ceremony was repeated

The [archive](https://photo.rgakfd.ru/photo/48932) dates the bread and salt photograph to 1914. The [local album](https://ok.ru/smolenskgu/album/55067737849880/976102119448) dates the same frame to 1912. The arch, flooring and the man's dark embroidered coat with white trousers resemble the [other platform scene](https://ok.ru/smolenskgu/album/55067737849880/976102119704). But a [dispatch from Smolensk in Irkutskaya Zhizn, issue 79, p. 2](https://upload.wikimedia.org/wikipedia/commons/1/10/%D0%98%D0%96_-_1914-079.pdf#page=2) reports that on 20 November 1914 (3 December Gregorian) Nicholas again stopped at 2 pm and received bread and salt. The [Smolensk museum](https://www.smolensk-museum.ru/afisha/virtualnie-vistavki/deyatelnoe-sostradanie-i-miloserdie-v-deyatelnosti-kn-m-k-tenishevoj/) also quotes the local paper of 22 November about this visit. Neither the ceremony nor the hour identifies the year. O976102119448 retains the interval 1912–1914. The location is provisional and depends on the match to the 1912 decoration. A dated print with a contemporary annotation could settle it.

## Two exposures on Novo-Peterburgskaya

[5-3028](https://photo.rgakfd.ru/photo/1084070) shows the horses farther up the street. In [5-3030](https://photo.rgakfd.ru/photo/1084074) the wheels reach the near left edge. Compare the line of flags over the right corner, the gable and pole on the left and the cross-street festoon. The cathedral appears at a different point in each frame.

[route.py](route.py) fits 42 image points in these two views and two wartime photographs, [P374954](https://pastvu.com/p/374954) and [P653802](https://pastvu.com/p/653802). The four observations are independent of the map pins on the photographs. The fit assumes a common street alignment, the corner and frontage of [Lanin's shop](https://pastvu.com/p/172376) at [no. 19](https://pech-info.ru/news/kx8s4jce21-obekt-kulturnogo-naslediya-smolenskoi-ob/) and the cathedral skyline. The position and size of the short row of shops on the other side can vary.

Run from the repository root with Python, NumPy and SciPy. The script reuses the [projection function](../station/geometry.py) and needs no image files.

```sh
python3 base/methods/imperial-visit/route.py
```

In `views` each observation gives the label and pixel coordinates from the upper left on a copy of the listed width and height. The optional third number scales the uncertainty. C and B represent the cathedral and bell tower. L and M are the ends of the shop facade. J, Jn, Js and S describe the gabled building and adjoining edge. A and P mark the arch and a pole. The suffix 0 usually indicates a foot point. The parameters at the top are estimates and their prior scales in local metres or degrees.

| Archive | East and north from 54.79 N, 32.05 E | Fitted heading | Rounded catalog estimate |
| --- | --- | ---: | ---: |
| 5-3028 | 66.0 m, 791.0 m | 170.2° | 170° |
| 5-3030 | 66.0 m, 790.1 m | 164.2° | 165° |

Removing the right shop, the opposite row or the skyline moves either estimate by at most 6 m in the tests shown. The difference between the two positions falls inside that sensitivity. The photographs establish a change in framing. They cannot resolve a one-metre move. The model tests a street identification and cannot prove that the structures survived unchanged between 1912 and the war.

## Bounds of the search

The register includes the nine consecutive shelf marks 5-3023 through 5-3031, three from 5-2447 through 5-2449 and the four returned between 5-1687 and 5-1691. The city search did not return 5-1688. The direct full-text search for its number was inconclusive. The neighboring web identifiers are unreliable guides to shelf marks. For instance, [1319816](https://photo.rgakfd.ru/photo/1319816) is Moscow in 1987, and [1084078](https://photo.rgakfd.ru/photo/1084078) is Crimea. Blank archive dates in the register remain blank.

Farther down the route, the [visit account](https://museumgagarin.ru/news/vizit_nikolaya_ii_v_smolensk_na_100_letie_otechestvennoy_voyny_1812_goda/) places the family on the Royal Bastion. The [caption of P2001833](https://pastvu.com/p/2001833) names the same site. Compare the grass bank and bench in [5-2238](https://photo.rgakfd.ru/photo/48922), the wooden steps in [5-2447](https://photo.rgakfd.ru/photo/49012) and the [frontal view](https://ok.ru/smolenskgu/album/55067737849880/975914269976). We marked the [earthwork](https://www.openstreetmap.org/node/7775325095), leaving the direction unknown. The [family album search](https://github.com/watchmesink/smolensk-photo-history/issues/14) is a separate comparison.
