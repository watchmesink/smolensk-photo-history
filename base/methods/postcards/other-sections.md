# Smolensk postcards outside the photographic sections

[Issue 70](https://github.com/watchmesink/smolensk-photo-history/issues/70) covers 22 objects from seven museums. The [museum register](../../museum-index.csv) keeps 19 subject locations. The map shows **18 provisional descriptions**. No item in this pass increases the count of distinct photographs beyond PastVu. Two streets need a landmark, a painting is excluded and one monument has a conflicting date.

## How to repeat the search

Use sections 1, 2 and 12 of the [State Catalog text snapshot](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e/data). Look up each `catalog_id` as `id`, check `regNumber` against `register_id` and use the museum accession in `gikNumber` to distinguish copies. The description, year field and period string can disagree. For objects dated only to the early 20th century the map uses the snapshot's 1901–1910 bounds for the print, subject to physical evidence. An earlier negative may survive on it.

```sh
python3 tools/catalog.py --series 'ММГ К-3416/1-8'
python3 tools/catalog.py --series 'ММКП 1217-1219'
python3 tools/catalog.py --series 'ВИЭМ КП 45-47'
python3 tools/catalog.py --series 'РОМК КП 18623/8'
python3 tools/catalog.py --overlap P254619
```

## Eight cards with one title

Read the [individual subject transcriptions](gagarin.csv) beside the [other color editions](editions.md). The first six cards measure 10.7 × 15.2 cm. Items 7 and 8 measure 10.9 × 15 cm. The year changes **one item after** the size changes. The register gives 1958 for 1–7 and 1959 for 8. [Stepchenkov](https://www.bipost.org/page.php?id=319) and the repeated subjects in [СОМ 14948](editions.csv) make reuse plausible. Neither measurement identifies the negative.

| ММГ К-3416 | Subject | What the comparison can establish |
|---|---|---|
| [1](https://goskatalog.ru/portal/#/collections?id=15754902) | Park of Culture and Recreation | [242749](https://pastvu.com/p/242749) gives 27 August 1958. The museum text leaves the entrance uncertain. |
| [2](https://goskatalog.ru/portal/#/collections?id=15754910) | House of Soviets | [402104](https://pastvu.com/p/402104) and [246628](https://pastvu.com/p/246628) refer to another issue. |
| [3](https://goskatalog.ru/portal/#/collections?id=15754959) | Central savings bank | Compare the [building](https://pastvu.com/p/411685) with the [1962 street view](https://pastvu.com/p/244928). This subject drops out of all three 1959 runs in СОМ 14948. |
| [4](https://goskatalog.ru/portal/#/collections?id=15754989) | Medical Institute | [402096](https://pastvu.com/p/402096) gives another 27 August printing. |
| [5](https://goskatalog.ru/portal/#/collections?id=15754998) | Palace of Pioneers | [402099](https://pastvu.com/p/402099) shows the former Budnikov house. |
| [6](https://goskatalog.ru/portal/#/collections?id=15755000) | Bolshaya Sovetskaya | [Hotel viewpoint](https://pastvu.com/p/242751) and [later replacement](https://pastvu.com/p/1286737) compete. No pin. |
| [7](https://goskatalog.ru/portal/#/collections?id=15755005) | House of Books | The subject of [402098](https://pastvu.com/p/402098) also occurs in the 1958 and 1962 lists. |
| [8](https://goskatalog.ru/portal/#/collections?id=15755011) | Smolensk hotel | Check the bus and pedestrians in [1959](https://pastvu.com/p/402103) and [1962](https://pastvu.com/p/244926) before linking the museum print. |

## Comparing the prewar cards

The comparisons below use existing local feature measurements of **public reproductions**. The museum items have text evidence only. A geometric inlier is a pair of features consistent with a common transformation. Coverage is the convex hull of those points on each reproduction. The previous observations used a 270-pixel long side, mutual RootSIFT matches with a 0.82 ratio threshold and a two-pixel tolerance for a partial affine fit. Use the linked public records to check the features. The repository holds no images.

| Printing on Commons | PastVu | Inliers / mutual pairs | Coverage | Implication |
|---|---|---:|---|---|
| [Verzilov 90](https://commons.wikimedia.org/?curid=17782883) | [171627](https://pastvu.com/p/171627) | 62 / 72 | 42.7%, 35.9% | The bust and tower give the existing boulevard view. |
| Same | [254619](https://pastvu.com/p/254619) | 89 / 95 | 46.3%, 39.0% | Already grouped with 171627. |
| [Dresden shop](https://commons.wikimedia.org/?curid=17803906) | [1371822](https://pastvu.com/p/1371822) | 74 / 86 | 35.4%, 37.6% | Gymnasium in the background. |
| [Another Dresden shop print](https://commons.wikimedia.org/?curid=119056535) | [911699](https://pastvu.com/p/911699) | 40 / 43 | 20.4%, 29.4% | Different view of Adamini’s monument. The first Dresden card has only two inliers here. |
| [Ranft and Gartvan](https://commons.wikimedia.org/?curid=117620736) | [282403](https://pastvu.com/p/282403) | 25 / 26 | 14.0%, 27.5% | Earlier comparison identifies matching trees and lawn. |
| [Verzilov 89](https://commons.wikimedia.org/?curid=114270928) | [208496](https://pastvu.com/p/208496) | 140 / 141 | 48.5%, 49.5% | A reliable comparison of the gate and monument. It cannot settle no. 10. |

**Maloyaroslavets.** [No. 90](https://goskatalog.ru/portal/#/collections?id=23452797) has the title and number of the Verzilov card. [The reserve dates the opening to 1912](https://www.smolensk-museum.ru/afisha/virtualnie-vistavki/45-let-muzeyu/sozdanie-i-otkrytie-bulvara-v-pamyat-1812-goda/), later than the structured upper bound. Use 1912–1917 provisionally for the proposed issue. The same source dates the unveiling of the Eagles Monument to 1913. [ММКП 1532](https://goskatalog.ru/portal/#/collections?id=22845010) describes the eagles, a rock and a climbing warrior. The date conflicts with the completed monument. Check for a model. [ММКП 993](https://goskatalog.ru/portal/#/collections?id=22845189) specifies red lettering on a 29 mm strip. The Dresden comparisons show why the publisher alone cannot identify the photograph. See the [earlier Granberg test](../early-prints/).

[ММКП 1218](https://goskatalog.ru/portal/#/collections?id=23290816) names Ranft and Gartvan. [ММКП 1219](https://goskatalog.ru/portal/#/collections?id=23290824) gives Lapin vertically at right. A [Lapin and Knopping view](https://commons.wikimedia.org/?curid=115166004) shares too little ground with [2709187](https://pastvu.com/p/2709187) to transfer that identification. For [ММКП 1217](https://goskatalog.ru/portal/#/collections?id=23290820) the balcony identifies [Dnieper Gate](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/dneprovskie-vorota-bashnya-frolovskaya/). The municipal history supports the site without establishing the card’s claim about firing a gun.

**Rostov and Torzhok.** [РОМК КП 18623/8](https://goskatalog.ru/portal/#/collections?id=22527846) gives a Moscow collotype dated 1912 and a handwritten June 1913 line. [ВИЭМ КП 46](https://goskatalog.ru/portal/#/collections?id=9313888) describes an opening, the monument at left and a tower at right. Both are no. 10. The latter's text says 1900s, its structured year is 1915 and a Torzhok postmark is dated 18 September 1916. [СОМ 14947/411](https://goskatalog.ru/portal/#/collections?id=6610837) is another no. 10 from 1915. Compare the breach, people and edges before merging any of the three. [No. 32](https://goskatalog.ru/portal/#/collections?id=9313885) gives children beyond an outer fence and arrived on 6 September. Compare [СОМ 14947/406](https://goskatalog.ru/portal/#/collections?id=6610494). [No. 1](https://goskatalog.ru/portal/#/collections?id=9313931) reached Torzhok on 25 December. Rails, a horse and a distant church still leave several points on the street open.

**Other collections.** A [column in Kineshma](https://goskatalog.ru/portal/#/collections?id=8945282) and the [family copy in Ulyanovsk](https://goskatalog.ru/portal/#/collections?id=8210374) point to Adamini’s monument. The latter describes a stepped base by the water and an onion dome with a cross. [The Volsk card](https://goskatalog.ru/portal/#/collections?id=14451622) names the sculptor and architect of the Lenin monument. Compare [the 1968 issue](https://pastvu.com/p/1017909). Exclude [the Hess reproduction](https://goskatalog.ru/portal/#/collections?id=22845705) and [Lukomsky’s artwork](https://goskatalog.ru/portal/#/collections?id=21253193). The latter was screened outside the seven registers above.
