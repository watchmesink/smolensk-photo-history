# Which fire tower took the photograph?

The [comparison register](views.csv) traces 27 reproductions to 11 PastVu records. Six of those records form the three paired panoramas taken from the **first district fire tower** at the City Duma. Two different photographs in the additional catalog, UB134_70a and UB134_70b, still fit the **third district tower** on Pokrovskaya Hill across the river. No new exposure has been counted.

## Two museum cards remain unassigned

| Item | Museum description | Decision |
|---|---|---|
| [СОМ 14947/427](https://goskatalog.ru/portal/#/collections?id=6610171) · Ф/987 · register 6359224 | Sepia phototype, 9 × 14 cm. The adjective before “tower” is abbreviated. | No district, publisher or usable skyline in the metadata. Both towers remain possible. |
| [СОМ 14947/428](https://goskatalog.ru/portal/#/collections?id=6611046) · Ф/988 · register 6358405 | Sepia phototype, 8.5 × 13.5 cm. The adjective is spelled out. | The smaller sheet might be trimmed or another issue. Neither its camera nor a common negative with /427 is established. |

The museum index had given the Duma as the provisional site for both. They now have `place_pending` and comparison links on both banks. There is also evidence for a [lookout at Veselukha](https://pastvu.com/p/171630). Even an explicit reference to a fire tower can leave more than two candidates.

## The Duma panorama

The [Duma tower](https://pastvu.com/p/2353241) stood near the corner of Glinki and Kommunisticheskaya. The six photographs span different directions. Three pairs were combined into wider views and a [later compilation](https://pastvu.com/p/260202) is also cataloged. Keep the composite records and the panel links separate when counting. The numbered order below follows the individual cards.

| Cards | Two-part view | Check |
|---|---|---|
| [1](https://pastvu.com/p/1680701) · [2](https://pastvu.com/p/1680700) | [North](https://pastvu.com/p/166677) | Blonye, diocesan school, Ascension and Dormition |
| [3](https://pastvu.com/p/1680475) · [4](https://pastvu.com/p/1680474) | [East](https://pastvu.com/p/166676) | Seminary, Kadetskaya Street and eastern wall |
| [5](https://pastvu.com/p/1679505) · [6](https://pastvu.com/p/1678218) | [Southeast](https://pastvu.com/p/166678) | The gate shifts from the right edge to the left. The road continues toward Roslavl. |

The register compares each card with one Commons and two OK publications. One OK source is explicitly cited by PastVu. It corroborates attribution but supplies no independent date. The Commons file called [View 28](https://commons.wikimedia.org/?curid=17792390) corresponds to card **6** here. Other overlapping views from this tower include [Dynkin's view](https://pastvu.com/p/429483) and [its reprint](https://pastvu.com/p/693965), [the closer view](https://pastvu.com/p/320540) and [a reprint](https://pastvu.com/p/1021360), and [a view shifted to the right](https://pastvu.com/p/525910). Some rooflines align between these groups. That alone cannot establish one exposure. The register uses the [postcard comparison method](../postcards/imperial.md#repeat-the-checks) at 463 pixels wide.

## Two photographs across the river

[The illustrated leaf](https://ok.ru/smolenskgu/album/55280747216920/890492533528) labels both views as Zadneprovye. Use fractions of the sheet from the top left. The horizontal range is 0.166–0.843. For the upper view use y 0.104–0.425 and for the lower view 0.556–0.882.

The [prewar street photograph](https://pastvu.com/p/173931) and [two](https://pastvu.com/p/1442901) [wartime](https://pastvu.com/p/913270) views constrain the third district station west of [the school at 2 Vitebskoye Highway](https://www.openstreetmap.org/way/114146391). Both [Sokolov's view](https://pastvu.com/p/170816) and [Bogdanov's view](https://pastvu.com/p/376495) show the tower from higher ground. The foreground buildings and the railway shift relative to the cathedral between those sites and the lower panel. Also check the [older third district print](https://goskatalog.ru/portal/#/collections?id=6611826) cited by [PastVu 231293](https://pastvu.com/p/231293). [Dorokhov's album](https://goskatalog.ru/portal/#/collections?id=10258010) names the tower as a subject.

### A check that does not require the original camera

Run `python3 base/methods/fire-towers/sites.py` from the repository root. The script checks the register, then computes bearings clockwise from north. The working origin is 54.79° N, 32.05° E. Distances are local approximations. The skyline controls use [Ascension](https://www.openstreetmap.org/way/237393630), [Dormition](https://www.openstreetmap.org/way/114517932), [Pozdnyakova](https://www.openstreetmap.org/way/78392602), [Oryol](https://www.openstreetmap.org/way/99413083) and [St Nicholas](https://www.openstreetmap.org/way/236241810). Coordinates are rounded to the visible features. Negative offsets place a landmark left of Dormition.

| Camera hypothesis | Ascension | Pozdnyakova | Oryol | Nicholas |
|---|---:|---:|---:|---:|
| Duma | −13.6° | +26.9° | +35.2° | −16.2° |
| Third district tower | +16.4° | −21.0° | −19.0° | +5.0° |
| Hillside above the station | +14.9° | −18.8° | −17.1° | +3.7° |

- On card 2, Ascension is left of Dormition. This favors the Duma.
- **UB134_70b**. At a width of 255 pixels, the candidate wall towers are near x 17 and 31, the cathedral at 184 and St Nicholas at 223. The third district order fits. The Duma reverses all three signs. These signs survive a ±20 m grid around each proposed tower. A hillside position fits the order too. The railway and the foreground are needed to distinguish them.
- **UB134_70a**. The light frontage spans about 60 pixels of 255. A 23 m frontage by the old [Novo-Peterburgskaya crossing](https://www.openstreetmap.org/way/97886946) subtends about 7.8° from the northern tower. A centered image would require a focal length of about 1.7 frame widths, plausible for this view. The Duma would see the facade almost end-on. The test depends on identifying the street. The bright structure near the far right remains unidentified.

The earlier local camera fit used seven views and 81 measured marks. Repeating the fit with the lower camera free of the shared tower position gave about (−94, 1026) m, roughly 9 m from the joint result. Omitting two chimneys shifted the lower solution by about 3 m. Moving the prior for the station east shifted it by 8 m. The public script reproduces the simpler directional test. The full fit uses reconstructed building sizes and is more sensitive to those assumptions. We retain both existing 20 m bands and the weaker conditional status of the upper panel.

The [wartime panorama of Zadneprovye](https://goskatalog.ru/portal/#/collections?id=10258216) is a separate 1941–1942 lead. A repeated place name alone cannot identify its camera.
