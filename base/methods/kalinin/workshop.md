# Which building was the prewar machine shop?

We can place the works on Vitebskoye Highway. We cannot identify the precise shop in either of Velikzhanin’s [1943 photographs](README.md). Keep **O881855302424** at the industrial site with no camera direction. Keep **R298628**, **UFR267398a** and **UFR267398b** within their existing 100 m search radii.

## Three publications, two museum descriptions

The [OK print](https://ok.ru/smolenskgu/album/55144877391896/881855302424), [EtoRetro no. 25](https://etoretro.ru/pic74695.htm) and [Andcvet no. 25](https://andcvet.narod.ru/USSR/06/asd25.html) share the same run of tall windows, marks in the snowbank and oblique view down the façade. The last two retain a caption naming the machine shop and highway. The [reprint test](../construction/) gives median prediction errors of 0.14 and 0.15 pixels respectively against the first. We count one exposure.

The Smolensk Museum Reserve lists [СОМ 12862/8](https://goskatalog.ru/portal/#/collections?id=6610022) on matte paper and [СОМ 12863/10](https://goskatalog.ru/portal/#/collections?id=6609189) on glossy paper. Both have dimensions recorded as 16,5х22,5. The same subject and size are consistent with either reprints or different photographs. No separate count follows from the museum descriptions.

[GASO Р-146](https://gaso-smolensk.ru/f-r-146-otkrytoe-akcionernoe-obshhestvo-kompleksnye-dorozhnye-mashiny-g-smolensk-1918-1941-1945-14-11-2003/) includes construction at the works and construction of housing. The [residential building](https://pastvu.com/p/239758) has stacked balconies facing the street. The shop is a long industrial hall. In 1943 the foreground ruin shows small high openings and a broken roof. No continuous sequence of features ties that wall to the shop windows. The [present workshop](https://www.openstreetmap.org/way/114724846) is also a poor match to the wall angle.

## Locate the chimney from the railway

1. In the [eastern view](https://ok.ru/starysmole/album/55424609878041/967993272089), the stack falls to the left of the [club](https://www.openstreetmap.org/way/78441890). In the [western view](https://pastvu.com/p/644510), it falls to the right. Fit the corners and openings of the club, a roadside building and gate, the stack and four track pairs. Measurements start at the upper left of 229 × 229 and 246 × 164 copies.
2. Fit the camera for [P512302](https://pastvu.com/p/512302) from the [railway reconstruction](../station/west.md). Leave out the measured stack tip at about (273, 94) in this 492 × 328 view. Predict its position from the two previous views.
3. Use only east and north from the fit to constrain the October reconstruction. The vertical datum in the railway model is local to the tracks. The club geometry is shared across the railway fits. This exercise recovers the rounded prior already used in [orient.py](orient.py). It is a consistency check with shared assumptions.

Run `python3 base/methods/kalinin/stack.py` from the repository root with NumPy and SciPy. [The script](stack.py) includes the observed coordinates, the assumed dimensions and the sensitivity tests. Positions are metres east and north of 54.79° N, 32.05° E. Distances below are measured on P512302.

| Trial | Stack east, north | Predicted tip | Miss | October bearing |
|---|---:|---:|---:|---:|
| Both views, 1.52 m gauge | −1,807, 1,030 | 278, 96 | 5.1 px | 197.7° |
| 1.435 m gauge | −1,807, 1,030 | 278, 96 | 4.9 px | 197.7° |
| Ignore the rails | −1,808, 1,031 | 276, 97 | 4.4 px | 197.7° |
| Remove stack observations | −1,825, 1,012 | 223, 99 | 50.0 px | 197.5° |
| East only | −1,805, 1,026 | 282, 98 | 9.7 px | 197.8° |
| West only | −1,815, 1,019 | 254, 108 | 23.6 px | 197.6° |

Using both views improves the fit to the tip. It gives little new information about depth in the October photograph. The far right of [the November panorama](https://photo.rgakfd.ru/photo/267398) shows a pale line at about column 509 and another shed beyond it. The line could also be damage to the print. The narrow strip has too few common features for the test applied to the two larger panels. We leave that strip uncounted. A dated factory plan locating both the chimney and individual shops would be the most useful new control.
