# A porch, a street corner and a distant skyline

Two photographs of a single landmark can be distinct exposures. These tests use small sets of measurements to check whether the same building geometry works in each view. The camera estimates have very different uncertainties.

| Script | Record | Fitted x, y (metres) | Bearing | Search radius in the catalog |
| --- | --- | ---: | ---: | ---: |
| [porch.py](porch.py) | [W373718](https://waralbum.ru/373718/) | −223, −2882 | 88° | 10 m |
| | [D18799346](https://www.bild.bundesarchiv.de/dba/de/search/?query=Bild+183-B10013) | −222, −2876 | 163° | 20 m |
| [office.py](office.py) | [M371a, upper photograph](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=371) | −570, −1115 | 142° | 50 m |
| [bakunina.py](bakunina.py) | [M361b, lower photograph](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=361) | −229, −629 | 304° | 200 m |
| | [R784512, 1953](https://photo.rgakfd.ru/photo/784512) | −484, −626 | 323° | 100 m |

## Run the checks

Use Python with NumPy and SciPy installed. Run at the repository root. The programs only read numeric annotations and the shared [projection code](../station/geometry.py).

```sh
python3 base/methods/street-pairs/porch.py
python3 base/methods/street-pairs/office.py
python3 base/methods/street-pairs/bakunina.py
```

The local origin is 54.79° N, 32.05° E. East and north are positive. Bearings run clockwise from north. Pixel positions refer to the working crops whose sizes are in each script. Measurements, initial values and alternatives are in the files. Each test fits all views, then removes landmarks. The field `sd` describes sensitivity within the model. The wider catalog radii allow for other uncertainties, especially changes in the buildings. A small residual alone cannot confirm a site.

## 1. Two sculptures at 25 Gagarina Avenue

[Waralbum](https://waralbum.ru/373718/) locates the former medical school. [The local newspaper](https://www.rabochy-put.ru/society/166691-otkrytie-perevernuvshee-istoriyu-ustanovleny-imena-8-tysyach-voennoplennykh-pogibshikh-v-smolenskom-.html) also places the school at the present veterans’ hospital. The calculation uses the [west entrance](https://www.openstreetmap.org/way/99884107) and assumes the porch still occupies the original site.

The strap, bag, flag and stance identify the same figure in all three views. The Waralbum photographer faced the building. In the Bundesarchiv photograph the second sculpture is visible past the first. Compare [PastVu 858863](https://pastvu.com/p/858863), which shows a closer profile and different condition of the flag. The flag tips are excluded. Dropping the porch columns changes the frontal bearing by about 10°. The position of the southern figure is particularly important for the side view.

## 2. At Vodyanoy Lane

Look at the five window axes and the balcony curving around the top floor. The corner of the former regional NKVD office spans what are now mapped as [13](https://www.openstreetmap.org/way/109930772) and [13A](https://www.openstreetmap.org/way/98350788) Dzerzhinskogo Street. The book shows a wooden structure in front. [PastVu 473434](https://pastvu.com/p/473434) shows a vehicle and a different alignment of the tree and windows.

The modern outline simplifies the corner. Removing the distant wing ends moves the first estimate by about 8 m. The fitted position for the comparison photograph also differs from the PastVu pin by about 40 m. Treat the entire northwest approach as a plausible search area.

## 3. Across Vorovskogo Street

[The city history](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/ulicy-goroda-smolenska/ulica-bakunina1/) describes textile workers’ housing on Bakunina Street. The skyline starts with [no. 9](https://www.openstreetmap.org/way/237967433). A [taller corner of no. 7](https://www.openstreetmap.org/way/237967389) interrupts the roofline. A gap separates its [north wing](https://www.openstreetmap.org/way/237967388) from [no. 5](https://www.openstreetmap.org/way/237967372). Compare [the overlapping 1970s views](https://pastvu.com/p/2671997) and [the continuation](https://pastvu.com/p/2672000).

The wartime photograph sees two sides of no. 5 with similar apparent widths. In 1953, the southern face is much wider. The change in alignment supports two separate positions on the opposite slope. Removing the left block moves the wartime solution about 90 m. Removing the last section of no. 5 moves the 1953 estimate by about 10 m. Its actual length before reconstruction remains uncertain.

The catalog pins use plausible positions near [the teaching institute](https://pastvu.com/p/837395) and [the new construction at Przhevalskogo and Vorovskogo](https://pastvu.com/p/479263). Both are consistent with the estimated directions. No specific window has been identified. A future test could add the prewar footprint and the level of the slope to the model.
