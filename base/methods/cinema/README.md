# Which cinema did the children visit?

[RGAKFD 0-252371](https://photo.rgakfd.ru/photo/256780) dates a group of children at a cinema entrance in Smolensk to 30 December 1943. The best fit we found is the **children's cinema, Детский**, in the former Latvian club. The [site pin](https://www.openstreetmap.org/?mlat=54.779050&mlon=32.053000#map=19/54.77905/32.05300) marks the likely western entrance area at 5 Barklaya de Tolli Street. It is provisional. Neither the camera distance nor the direction is secure.

The catalog joins the archive print, Aml's item 125 and three local album copies under `R256780` in [publications.csv](../../publications.csv). The [local caption](https://ok.ru/smolenskgu/album/55785048375320/875533170456) mentions a first screening. The lettering on the wall says КИНО ТЕАТР. It supplies neither a proper name nor a programme. A first screening after liberation remains unverified.

## Why this building

The [city street history](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/ulicy-goroda-smolenska/ulica-barklaya-de-tolli1/) puts the Latvian club on the same side as the House of Party Activists. See the [park view](https://pastvu.com/p/411320) and [the other side of the street](https://pastvu.com/p/411324). [Entry 12](../../streets-1941.csv) in the occupied city's [renaming order](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf) connects Красногвардейская with Крепостная. A wartime view in [Zvereva, note 89](https://theatre.sias.ru/upload/iblock/21a/imti_2016_14_113_182_zvereva.pdf#page=15) identifies the People's Theatre at 5 Krepostnaya, opened on 23 August 1942. The five eastern bays and pediment match the eastern end of the building in [P2247770](https://pastvu.com/p/2247770). A tree stands in front. The wartime angle gives little detail of the entrance at the far end.

[The cinema history](https://smolgazeta.ru/kray-smolenskiy/113808-iz-istorii-smolenskih-kinoteatrov.html) dates Детский to 1938 and the name Смена to January 1960. PastVu lists P2247770 under 1938 but also records a [source](https://vk.com/photo-215441150_457240319) dating the reproduction to the second half of the 1940s. The film title Клятва is ambiguous. Use this view for the architecture only.

## The poster hides two openings

The close view initially appears to have a different entrance. The two central doors in the archive view sit under a shallow projecting band with two lights. In the street view a large poster hides nearly all of this part of the building. A third, outer opening is visible at the right edge of the archive view. The outer door on the left of the poster would be outside the crop.

Run `python3 base/methods/cinema/doors.py` from the repository root. Coordinates below are readings from existing copies, measured right and down from the top left. Use the same crops, archive **R** at 328 × 426 and PastVu **P** at 246 × 164. The script uses no images.

- Fit the horizontal projection from the left end of the band (R 59 to P about 99), the second opening's right jamb (255 to 131.6) and the next left jamb (290 to 139.4). The left end is uncertain because of the board.
- Read the R lintel from (78,168) to (255,192), the P lintel at about y = 101.8. The band rises about 27.5 pixels above the lintel at R x = 255 and 6 pixels at P x = 131.6. Assume vertical edges are parallel in the two small crops. Vertical scale varies across this plane.
- The two projected openings span x = 101.5–113.5 and 120.4–131.6. The poster covers roughly 101–125 here. The exposed end of the second opening fits.

| Check away from the three horizontal anchors | From R | Predicted on P | Read on P, approximately |
|---|---:|---:|---:|
| End of band | 266, 167 | 134, 96 | 133, 96 |
| Bracket top | 254, 111 | 131, 84 | 130, 84 |
| Bracket foot | 230, 142 | 127, 92 | 126, 91 |
| Lamp | 257, 131 | 132, 88 | 133, 88 |
| Faint mark on pier | 275, 204 | 136, 104 | 135, 104 |

Tiny features can be a couple of pixels off. The bracket and lamp project out of the plane. Varying the hidden end by two pixels, the right jamb readings by about half a pixel and the band height from 5 to 7 pixels gives x = 111–116 for the first visible opening's right jamb. It still falls behind the poster.

**Could these be all three doors?** Assign the first R jamb to the outer left door in P at x = 83 and retain the two right anchors. The lamp still fits, but the right edge of that first opening lands at x = 107 instead of 95. Alternatively fit both left jambs and the far right opening. The second door then ends at 122 instead of 132. This makes the three-door interpretation unlikely. The four-door solution has its own weak point. P shows a dark upper window on the right. That area in R is very bright and crossed by branches. The window cannot be confirmed. Alterations and a different temporary hall remain possible.

## Other halls and the date

- The [soldiers' cinema](https://pastvu.com/p/594599) in the former choral synagogue had a pointed arch and twin towers. See [the earlier building](https://pastvu.com/p/1600384) and [its history](https://smolgazeta.ru/daylynews/113024-iz-istorii-smolenskih-kinoteatrov.html).
- The [new Oktyabr](https://pastvu.com/p/2685049) has a monumental columned entrance. Its formal opening was in 1948. [A screening in July 1943](https://smolgazeta.ru/kray-smolenskiy/113808-iz-istorii-smolenskih-kinoteatrov.html) shows why the opening year alone cannot exclude it. A side entrance is conceivable.
- [An archived account](https://web.archive.org/web/20260208041805/https://old-smolensk.ru/?p=27891) associates a projectionist with Детский in 1944. The post cites V. Zimnokh, *Рабочий путь*, 6 September 1991, p. 4. We checked the post text only. We found no accessible December 1943 listing confirming a reopening or a specific film. [The regional film distribution office, ГАСО Р-2437](https://gaso-smolensk.ru/f-r-2437-smolenskaja-oblastnaja-kontora-po-prokatu-kinofilmov-glavnogo-upravlenija-kinofikacii-i-kinoprokata-gosudarstvennogo-komiteta-soveta-ministrov-rsfsr-po-kinematografii-g-smolensk-1942-12/) is a lead for dated booking records. A showing log for 30 December or a full frontal view without the poster would make a stronger test.
