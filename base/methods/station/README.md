# Can we locate four exposures of the old station in 1943?

**Result so far** — the four views are mapped with approximate camera positions. Search the seed for `UFR267382a`, `UFR267382b`, `R339700` and `R339808`. The length of the south building is the largest unresolved assumption in this test.

A [comparison across the southern tracks](platform.md) adds a wartime exposure, revises the platform camera in A0294 and tests the Hungarian hospital train sequence against PastVu. It also checks the two directions of view at the Pyatnitsky overpass.

For a separate question, see [Smolensk East and the sorting yard in 1942](east.md). The wartime railway had two locomotive depots, independent of the two passenger buildings at the main station.

See also [two views west of the station](west.md). The same building changes scale between two photographs on Vitebskoye Highway. A reverse view from the river side helps place it among the tracks.

[The field post photographs](postal.md) give an independent test of the western freight sidings. Four winter views now have approximate bearings and three retain only the site.

[Album 261](album261.md) has three Smolensk captions for snow and railway work. The comparison includes a provisional station location attributed to the theatre and two prints of a clearance crew under damaged arches.

## Sources and observations

The station had two parallel buildings connected over a driveway. See [the city's account](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/vokzal-v-smolenske/) and the [local history with period views](https://drygoi-smolensk.ru/history/tri-vokzala-nemnogo-iz-istorii-zheleznyih-dorog-goroda_13736/). The north entrance has one large arch. The south entrance has a central gable with three upper windows. The present station was built later.

- [RGAKFD 0-256266](https://photo.rgakfd.ru/photo/267382), October 1943, has two panels. The left panel shows the remains of the west wing, with two upright walls. In the right panel the roof trusses, windows and gable of the south station are visible. The working hypothesis is that the photographer turned in place. Rerun with `--separate` to relax that assumption.
- [0-120045](https://photo.rgakfd.ru/photo/339700), dated 1943, and [0-222766](https://photo.rgakfd.ru/photo/339808), October 1943, show railway troops in front of the same walls. The foreground changes between exposures. The solver allows the positions to differ.
- Controls include the [platform](https://pastvu.com/p/299720), the [driveway](https://pastvu.com/p/308688) and the [opposite building](https://pastvu.com/p/299718). The [historical drawing](https://commons.wikimedia.org/wiki/File:Железнодорожный_вокзал_в_Смоленске.jpg) is a guide to proportions. The later entrance differs from it. A [railway model discussion](https://scaletrainsclub.com/board/viewtopic.php?t=18240) also notes discrepancies and names a possible source of plans.
- Look up each `A`, `O` and `S` ID in [publications.csv](../../publications.csv). `A0860` and `A1048` refer to prints of `RWZ26848` and `RWZ26851`. Rail observations use the larger `S254410` print of `A0293`. For `P` codes, append the number to `https://pastvu.com/p/`.

## Reproduce the test

The optional calculation needs NumPy and SciPy. It runs offline using only numerical observations. We tested with Python 3.11.7, NumPy 2.3.3 and SciPy 1.16.2. From the repository root, run any of the following.

```sh
python3 base/methods/station/reproduce.py
python3 base/methods/station/reproduce.py --length 59
python3 base/methods/station/reproduce.py --no-rails --no-heights
python3 base/methods/station/reproduce.py --separate
```

[terminals.py](terminals.py) defines the building geometry, initial estimates and 15 views. [reproduce.py](reproduce.py) adds the two panorama panels and constraints from the rail heads, people standing on the platform and the alignment of the two panels. [geometry.py](geometry.py) fits a perspective camera to each view and shared dimensions to the group using robust least squares.

Each view specifies an ID, working width and height in pixels, initial east and north coordinates in meters, an initial bearing, observed points and options. A point such as `WK:162,57,1.3` records a horizontal and vertical pixel coordinate from the top left with a relative error multiplier of 1.3. A missing component is marked with an underscore. The 309 marks refer to the crops used during research. Measurements in a different crop must be transformed first.

The local origin is 54.79° N, 32.05° E. Divide east by 64,327.93 to get a longitude offset in degrees and north by 111,319.66 to get a latitude offset. A bearing is clockwise from true north. In a parameter pair the first number is the starting value and the second sets the scale of its penalty. These assumptions include track alignment, platform height and approximate human height. The fit alone cannot recover true scale.

## Interpretation

The reference fit gives a south building length of 54.95 m. The alternate fit uses a strong prior of **64 ± 0.55 m** and settles at 63.00 m. This is a stress test. Neither value has been verified from a survey.

| Exposure | Bearing in reference fit | Change in position |
|---|---:|---:|
| 0-256266, left | 40.4° | 13.8 m |
| 0-256266, right | 69.1° | 13.8 m |
| 0-120045 | 56.6° | 16.5 m |
| 0-222766 | 56.6° | 16.2 m |

The last column measures the difference between two reconstructions. It cannot tell us the true error. An independently dimensioned as-built plan of the **south, Riga–Oryol** station or a surveyed track layout tying both building corners to surviving landmarks would test the scale and the absolute location. Cite the archive, sheet, date, endpoints and units. Test a second plausible layout before proposing a correction.

