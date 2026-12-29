# Two addresses for the labor exchange

A change of address in March 1943 separates two groups of photographs. S. A. Amelin marked both sites in the legend of his map of occupied Smolensk in the [Menshagin volume, PDF page 338](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=338). Compare the photographs on [page 409](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=409). The numbers below are markers on the map.

| Marker | Evidence | Location in the catalog |
| --- | --- | --- |
| 10 | [W342934](https://waralbum.ru/342934/), dated 1942. The sign by the door has a room directory. The lower picture on page 409 shows the same queue. | East side of Glinki Street by the north wing of the former Assembly of Nobility. The choice depends on the date assigned by Waralbum. |
| 11 | [K935274](https://nat.museum-digital.de/object/935274), dated 25 September 1943, and M409a, upper picture on page 409. Compare the wording, infilled openings and narrow recess above the sign. The people and the condition of the doorway differ. | Former government offices between the theater and Blonye Garden, near the passage at the west end of the eastern block. |
| 12 | The same map labels the newspaper offices of *Новый путь* from 1942. | [EZ006](https://theatre.sias.ru/upload/iblock/21a/imti_2016_14_113_182_zvereva.pdf#page=3) shows a horse cart and bundles at the publishing office. The photograph appeared on 15 October 1942. The day of exposure is unknown. |

The archive list of street names, [GASO Р-2573/1/1, folio 43](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf), distinguishes Парковая from Кирочная on different parts of Ленинская. Searching today's street by a wartime building number can put the pin in the wrong block.

## Reading the publisher’s address

The caption reproduced by S. Zvereva identifies the press office opposite the theater on Театральная площадь. In [the December 1941 street index](../../streets-1941.csv), row 41, the preceding name is улица Карла Маркса. Compare the long two-story facade on the left in [the westward view](https://pastvu.com/p/308605) with [the reverse view](https://pastvu.com/p/347306) and [the former row from above](https://pastvu.com/p/927881). Marker 12 places the entrance in the eastern section. EZ006 probably looks west from the street immediately north of that row. The 50 m band accommodates uncertainty about the exact doorway.

## Reproduce the transfer

Run `python3 base/methods/blonye/transfer.py` from the repository root with standard Python 3. No files are fetched. The measurements refer to a rectangle on PDF page 338, from 54.7% to 60.0% of the page width and from 62.5% to 69.7% of the height. The origin is at the top left of that rectangle, with 1,060 units across it. The page measures 1,111.56 × 831.60 PDF points. Use the same scale on both axes.

The script fits translation, rotation and uniform scale to the four corners of [Blonye Garden](https://www.openstreetmap.org/way/98240610), then leaves out one corner at a time. The rounded modern corners are approximated by intersecting the straight sides. Local coordinates in metres increase east and north from 54.79° N, 32.05° E.

| Marker | Estimated x, y (m) | Largest shift after omitting a corner |
| --- | ---: | ---: |
| 10 | −72, −926 | 4.1 m |
| 11 | −205, −831 | 3.4 m |
| 12 | −150, −827 | 4.0 m |

Omitted corners give prediction errors of 4–8 m. The small shifts measure sensitivity to the selected corners only. The cartographer drew arrows at the scale of a city map. Street widths, the placement of an arrowhead and later changes in building outlines add uncertainty.

The tip of marker 10 lands in a yard about 29 m from the [north wing](https://www.openstreetmap.org/way/239326025). We pin the building group on the same side of the street, near [the wartime municipal offices](https://pastvu.com/p/796928). Compare the [1918 frontage](https://pastvu.com/p/369817). For marker 11 the [wartime view from Leninskaya](https://pastvu.com/p/347304), [opposite side on Karla Marksa](https://pastvu.com/p/308605) and [postwar aerial photograph](https://pastvu.com/p/927881) show the buildings before [demolition in 1967](https://pastvu.com/p/249200). All three catalog entries use scene pins. Identifying the exact entrance would require independent evidence such as a contemporary plan or a wider view with a fixed neighboring feature.

## Nearby institutions

The same map helps place the [civilian hospital](hospital.md). One street view links nineteen photographs to the block. A book caption independently places another interior at the same address.
