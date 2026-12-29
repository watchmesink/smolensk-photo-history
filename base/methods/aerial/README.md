# Four oblique views of the eastern wall

In **A0542** the line of the wall changes direction twice across a snowy slope. The last square tower barely fits in the frame. How much does identifying that one tower change the estimated position of the aircraft?

These four views come from [Aml’s compilation](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095). Use the survey IDs in [publications.csv](../../publications.csv) to locate other editions. The numbers refer to the order in the survey. They are unrelated to the pagination of Amelin’s books. The broad 1941–1945 dates come from the collection. We have no flight log.

| Exposure | Working crop in pixels | Landmarks and checks | Estimated heading |
|---|---:|---|---:|
| A0197 | 625 × 439 | [Zaaltarnaya Tower](https://www.openstreetmap.org/way/99413162) at left, [Avraamiev Gate](https://www.openstreetmap.org/way/78392612) at right. The church and belfry of [St Abraham’s Monastery](https://www.openstreetmap.org/way/99250460) stand between them. Compare [a view from the wall](https://pastvu.com/p/387983). | 246° |
| [A0541](https://ok.ru/starysmole/album/55583787778073/863581131801) | 625 × 394 | The [cathedral](https://www.openstreetmap.org/way/114517932) and [Iron Bridge](https://pastvu.com/p/604749) are behind [Pozdnyakova](https://www.openstreetmap.org/way/78392602) and [Veselukha](https://www.openstreetmap.org/way/99413191). The broken trusses are approximate controls. | 265° |
| A0542 | 625 × 419 | Follow the line north from Zaaltarnaya through Avraamiev Gate to [Oryol](https://www.openstreetmap.org/way/99413083). Just past a [bend in the wall](https://www.openstreetmap.org/way/117507990), the square tower should be Pozdnyakova. A second print is on album sheet 69, panel 2. | 216° |
| [A1007](https://ok.ru/starysmole/album/55424682033177/876471742233) | 625 × 403 | The interior of Oryol is visible above its parapet. [A view from Oryol](https://pastvu.com/p/327800) shows the same two towers beyond it. The model puts the camera above the top of Avraamiev Gate, suggesting a low pass. The platform is uncertain. | 350° |

## Run the check

With Python, NumPy and SciPy installed, run these commands from the repository root.

```sh
python3 tools/catalog.py --view aerial
python3 base/methods/aerial/reproduce.py
```

The [script](reproduce.py) uses the [station projection model](../station/geometry.py) with 37 observations. Image coordinates start at the upper left of each working crop. In the model, x points east and y points north in metres from 54.7900° N, 32.0500° E. Azimuth runs clockwise from north. The elevation origin is approximately the cathedral forecourt. The catalog contains the horizontal projection of the estimated camera position. All heights, lens properties and crop offsets are estimates.

- `Z A O P V D` stand for Zaaltarnaya, Avraamiev Gate, Oryol, Pozdnyakova, Veselukha and Voronina. Suffix `0` marks the foot and `l/r` the lateral extent of a tower. `R` is the bend.
- `U B X` mark the monastery church, its belfry and a possible seminary roofline. `H G` mark the cathedral and its belfry. `BL BN` approximate the river crossing on the former Iron Bridge.
- The final rows give horizontal shifts in metres after removing selected marks or relaxing the height assumptions. Removing Pozdnyakova moves **A0542 by about 129 m** but moves A1007 by less than a metre. Removing the bridge controls moves **A0541 by about 69 m**. This tests the dependence on the chosen landmarks. It cannot establish a guaranteed error bound.

## Check the whole print first

A full view and four details in the compilation (A0947–A0951) match one [vertical survey already on PastVu](https://pastvu.com/p/2584869). North is down. Check the river bend, the bridges and the street pattern in the overlap before recording any crop. A1008 also appears as [P604748](https://pastvu.com/p/604748). These six publications contribute **zero** new photographs.
