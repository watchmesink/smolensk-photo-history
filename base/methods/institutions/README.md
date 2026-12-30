# From an institutional caption to a street address

A cataloger can identify a building by its use and leave the street unknown. The 1943 photographs below have short captions in the Russian State Archive of Film and Photo Documents (РГАКФД). Treat each proposed address as a hypothesis. The [2018 Smolensk discussion](https://forum.smolensk.ws/viewtopic.php?p=9926621#p9926621) is especially useful because participants considered several addresses. We used the text, sequence of the discussion and attachment names. We have no direct visual comparison with the forum attachments. The measurements below are from archive and PastVu material already available for research.

## Four estimated camera positions

Run these scripts from the root with Python 3, NumPy and SciPy. They share the [station projection model](../station/geometry.py). All measurements are in the scripts. None of the commands retrieves any material.

```sh
python3 base/methods/institutions/school.py
python3 base/methods/institutions/dormitory.py
python3 base/methods/institutions/apartments.py
```

| Archive inventory and record | Proposed modern landmark | x, y (m) | Bearing | Search band |
| --- | --- | ---: | ---: | ---: |
| [П-2904](https://photo.rgakfd.ru/photo/1199620) | [16 Nikolaeva](https://www.openstreetmap.org/way/98882026), street side | −782, −1861 | 37° | 50 m |
| [П-2905](https://photo.rgakfd.ru/photo/1199624) | Same building, courtyard | −744, −1743 | 172° | 50 m |
| [П-2874](https://photo.rgakfd.ru/photo/1197382) | [7/2 2nd Krasninskaya](https://www.openstreetmap.org/way/98938906), probable site | −551, −2086 | 3° | 100 m |
| [П-2911](https://photo.rgakfd.ru/photo/1199934) | [47 Nikolaeva](https://www.openstreetmap.org/way/100188044) | −1092, −1921 | 223° | 50 m |

Coordinates are metres east and north from 54.79° N, 32.05° E. Bearings increase clockwise from true north. The bands allow for other plausible camera positions at each site. A wrong building identification could move the pin much further.

### 1st Krasninskaya, today's Nikolaeva Street

The archive describes П-2904–2905 as a former sergeant school. [Aml's two-image reply](https://forum.smolensk.ws/viewtopic.php?p=9926847#p9926847) separates the [Zvezdochka kindergarten](https://www.smoladmin.ru/gostyam-i-zhitelyam/obrazovanie/doshkolnoe-obrazovanie/municipalnoe-byudzhetnoe-doshkolnoe-obrazovatelnoe-uchrezhdenie-detskij-sad-10-zvezdochka-goroda-smolenska-mbdou-detskij-sad-10-zvezdochka/) from the orphanage under discussion. [The next reply](https://forum.smolensk.ws/viewtopic.php?p=9926858#p9926858) explicitly mentions the sergeant school. [The western corner](https://pastvu.com/p/2668031) and [the lower central section](https://pastvu.com/p/2671999) appear in a 1978–1979 street survey. The change in height, window spacing and dormers are useful controls. The long stair window belongs to a projection missing from the present outline.

The two cameras are fitted together using 30 observations. The model uses wings of 29.6 and 39.2 m with a recessed two-storey link. Reversing their lengths moves the courtyard camera about 14 m and increases the loss from 10.87 to 21.69. Equal wings are also plausible. Omitting the window spacing rotates the street camera about 5°. A plan showing the old stairway could improve the test.

The officers' apartment building further west is a separate identification. See the [local history of the block](https://journal.smolensk-i.ru/053/09/) and the [opposite view](https://pastvu.com/p/251090). The corner balconies, short upper storey and lantern are visible from both positions. The 1943 photograph includes more of the northern side. Removing the distant end of that wall shifts the estimate by about 27 m.

### 2nd Krasninskaya

[П-2873](https://photo.rgakfd.ru/photo/1197380) is at the medical institute. A dormitory follows it in the inventory. [Aml's correction](https://forum.smolensk.ws/viewtopic.php?p=9926889#p9926889) connects the dormitory to the street called Штудентенхеймштрассе in the [1941 street order, record 110 in the index](../../streets-1941.csv). The name alone gives no house number.

At the eastern end of the street the L-shaped plan agrees with the projecting end wall and high corner in the archive view. A separate [wartime view of the cooperative school](https://pastvu.com/p/2068157) shows the tall corner with a Red Cross flag. Its description dates the original construction to 1939 and partial restoration to 1948. Compare the same side in [PastVu 551111](https://pastvu.com/p/551111) and [1663881](https://pastvu.com/p/1663881). Removing the west end from the test moves the camera 24 m. Listings for house 7 give postwar dates of [1945](https://ossdoc.ru/mkd/smolenskaya-oblast/smolensk/ul-krasninskaya-2-ya-7) and [1958](https://domscanner.ru/houses/smolenskaya-oblast/smolensk/ul-krasninskaya-2-ya-44045d5/). The wartime photograph establishes that the corner block predates both listings. A repair plan could test how much of the rear wing survived.

## Five scene pins

- **[П-2895](https://photo.rgakfd.ru/photo/1199522) and [П-2896](https://photo.rgakfd.ru/photo/1199524).** The orphanage has statues of young pioneers at the entrance. Follow the [1938 directory alternatives](https://forum.smolensk.ws/viewtopic.php?p=9926626#p9926626), [identification from a 1941 aerial photograph](https://forum.smolensk.ws/viewtopic.php?p=9927407#p9927407), [question about the canopies](https://forum.smolensk.ws/viewtopic.php?p=9927422#p9927422) and [site visit](https://forum.smolensk.ws/viewtopic.php?p=9927664#p9927664). The [proposed building at 40/4 Frunze](https://www.openstreetmap.org/way/98019661) has a long continuous west side and two courts on the east. Both courts could fit the second view. A [published wartime report](https://loveread.ec/read_book.php?id=68203&p=106) distinguishes the city's home from the earlier one at [Volkovo, outside the city](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=422). The address remains provisional.
- **[П-2901](https://photo.rgakfd.ru/photo/1199602), [П-2902](https://photo.rgakfd.ru/photo/1199606) and [П-2903](https://photo.rgakfd.ru/photo/1199608).** The colonnade appears at opposite ends of two views. The [wartime courtyard scene](https://pastvu.com/p/1248368) shows the same arrangement of two rows of windows behind columns, with a much smaller row above. The comparison pin on PastVu is approximate. See the [2018 discussion](https://forum.smolensk.ws/viewtopic.php?p=9926894#p9926894) and [2020 account of Amelin's discovery of other views](https://drygoi-smolensk.ru/history/voennyiy-gorodok-smolenskogo-voenno-pehotnogo-uchilishha-unichtozhennyiy-vo-vremena-velikoy-otechestvennoy_18433/). Use the former infantry school grounds between Kotovskogo and Lavochkina. The street pattern and site identify the compound. The modern buildings cannot provide exact corners for the old ones. П-2902 relies most heavily on the grouping of the photographs.

A useful follow-up would be a prewar plan or a second archive reference that tests one of these addresses. See [the street index and the factory comparison](survey.md) for the other buildings in [Issue 35](https://github.com/watchmesink/smolensk-photo-history/issues/35).

## A brick facade on Zapolnaya

[П-2868](https://photo.rgakfd.ru/photo/1197340) and [П-2869](https://photo.rgakfd.ru/photo/1197350) have a bracketed word for “institute” in the archive captions. We place both at the former electrical technical school. Check the following clues in order.

1. [PastVu 403376](https://pastvu.com/p/403376) gives the name and street. Three vertical openings form a recess in the center. The upper balcony spans the middle opening and the lower one spans all three. Two blind semicircles flank the upper storey. In the closer archive view the side of the entrance block is out of frame. In the wider view the nearest sentry box stands clear of the return wall and a barrier crosses the yard. The PastVu photograph has a closer wooden structure covering part of that wall.
2. [The wartime location list, post 709](https://smolbattle.ru/threads/Сведения-о-размещении-немецких-организаций.91/#post-709) names the technical school and school No. 27 as two former headquarters sites. The period it gives ends in February 1943. The archive gives only a year for these photographs. Their dates cannot establish who occupied either building that day.
3. [S. A. Amelin’s plan on PDF page 338](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=338) has two markers numbered 6 on the south side of Zapolnaya. The western outline has a projecting center and two wings towards the road. It is close to the continuation of Volodarskogo, catalogued as Technikumstraße in [the 1941 street order, entries 75 and 80](../../streets-1941.csv). The street name corroborates the area. It cannot identify a building by itself.
4. The plan check keeps [school No. 27](https://www.openstreetmap.org/way/99549271) out of the fit. The predicted center of the eastern block is about 8 m from the present school center. The old [discussion about a competing address](https://web.archive.org/web/20260122093922/https://old-smolensk.ru/?p=7072) illustrates the risk of projecting later premises back to the war.

Run `python3 base/methods/institutions/energy.py` from the repository root with NumPy and SciPy installed. The [script](energy.py) uses 77 image measurements, a plan and three street points around [Volodarskogo](https://www.openstreetmap.org/way/116000491) and [Herzena](https://www.openstreetmap.org/way/116000465). The fourth point is near the former [Upper St Nicholas church](https://pastvu.com/p/502405). The map crop is specified as fractions from the left and top of the PDF page. The entrance is the outer end of the middle projection. The local origin is 54.79° N, 32.05° E. Distances are in meters.

| Archive number | Approximate east, north | Bearing | Shift if the PastVu view is omitted |
|---|---:|---:|---:|
| П-2868 | 614, −1630 | 182° | 4 m |
| П-2869 | 598, −1681 | 156° | 7 m |

The plan alignment alone has residuals up to 17 m. Changing the entrance width moves one camera by 11 m. The 50 m bands allow for uncertainty in the street line and the dimensions of the lost building. Compare the [postwar street in 1957](https://pastvu.com/p/1485928).

## Two views of the House of Specialists

Compare [the prewar photograph](https://pastvu.com/p/352455) with [a wreck on the former Kyiv highway](https://pastvu.com/p/252413). The change in the height of the roof and the rhythm of the windows on the south side identify the same corner. Use the combined frontage of [12/1 Gagarina](https://www.openstreetmap.org/way/98938949) and the [adjoining wing](https://www.openstreetmap.org/way/98938961). Search [the publication list](../../publications.csv) for A0298 and A0299.

In **A0298** nearly the whole south wing extends left of the corner. The road is crowded, with a chimney in the foreground. In **A0299** two soldiers stand by a bus. Its window frames and the curved ribs of its roof remain visible. In the closer PastVu view the vehicle body is crushed and the far end of the south wing is outside the frame.

Run `python3 base/methods/institutions/specialists.py` to fit the two controls and the two photographs together. The 23 observations in A0298 put the camera near **(−176, −2008), facing 328°**. The 19 in A0299 give **(−187, −1989), facing 342°**. Removing the north end shifts the two positions by about 17 m and 9 m. Removing both controls moves them by less than 2 m. All fits share the same approximate footprint. Both catalog positions have 50 m search bands.
## Four classrooms in the Second Girls’ Gymnasium album

The [cover](https://ok.ru/starysmole/album/55424682033177/884892814361) reads «Смоленская Вторая женская гимназия». Several plates in the sequence are also on PastVu. Match the [entrance](https://pastvu.com/p/931343), [staff meeting](https://pastvu.com/p/931344) and [dance lesson](https://pastvu.com/p/931349). Another plate shows a [fifth-year classroom](https://pastvu.com/p/931345). These records date the album to 1913–1914 and cite the 2012 book by Ю. А. Балбышкин and Л. Л. Степченков. We use the range as a series estimate. The publication year is missing from the album citation.

| Classroom plate | Distinguishing details |
| --- | --- |
| [Main section](https://ok.ru/starysmole/album/55424682033177/884892833049) | Fruit on a plate and a vase on the foreground table. |
| [Parallel sixth-year section](https://ok.ru/starysmole/album/55424682033177/884892832793) | Two girls on the nearest bench. A double door separates two arched recesses. |
| [Model school](https://ok.ru/starysmole/album/55424682033177/884892832537) | Younger class, a woman standing behind the pupils, and a table at left. The association with the same site rests mainly on the album. |
| [Fourth-year class](https://ok.ru/starysmole/album/55424682033177/884892832025) | A woman at the desk by the door. The doorway sits in a shallow recess. |

The [site history](https://goru.travel/place/byvshiy-dom-kuptsa-lanina) connects the [corner building](https://www.openstreetmap.org/way/239326010) with the [school wing](https://www.openstreetmap.org/way/239326011). The four scene pins share a location at 27/20 Bolshaya Sovetskaya. No floor or bearing is inferred. We left the [staff portrait by a wooden wall](https://ok.ru/starysmole/album/55424682033177/884892833305) out because the background does not identify a building. [GASO fond 80](https://gaso-smolensk.ru/f-80-smolenskaja-2-ja-zhenskaja-gimnazija-g-smolensk-1886-1918/) covers the Second Gymnasium. Its online description does not establish that the archive holds this album.

## A two-storey building on Dzerzhinskogo Street

[П-2898](https://photo.rgakfd.ru/photo/1199574) has an institutional label in the archive. A tempting match on this street is the [regional NKVD headquarters](https://pastvu.com/p/473434) at no. 13. Its five floors and rounded corner rule it out.

The sequence runs from west to east on the north side of the street, near present-day [no. 12](https://www.openstreetmap.org/way/99005837) and [no. 10](https://www.openstreetmap.org/way/109930770). Compare the [district zemstvo offices](https://pastvu.com/p/231637) and [the former offices in 1919](https://pastvu.com/p/337573) with [the wartime street view](https://pastvu.com/p/2571342). Follow the pointed openings up to a group of three, a single narrow bay and the tall stair window. The modern wing has a projecting balcony over wide shopfronts. [A burnt vehicle](https://pastvu.com/p/2262504) blocks part of that wing in another exposure. [A second winter view](https://pastvu.com/p/2259971) extends the row to the east. [The tramway work party in 1945](https://pastvu.com/p/2667637) gives the reverse angle. The archive view is closer, with exposed brick infill, a tree and a gate at the right edge.

Run `python3 base/methods/institutions/dzerzhinskogo.py` from the repository root with NumPy. The two sets of edges in the photograph give a bearing of about 78°. Assuming a height of 8.5 m and a facade near (−333, −1215) places the camera at (−368, −1223). Forcing a higher horizon for a standing photographer moves the estimate about 5 m. The 50 m search band allows for street realignment, unknown floor height, crop and the lack of an original footprint. It does not measure the fit residual.

The neighboring archive [П-2899](https://photo.rgakfd.ru/photo/1199598) is already on [PastVu](https://pastvu.com/p/2571343). The descriptions differ in date. Compare the broken roof, isolated post, three stair projections and the debris in the street. That second view is excluded. We leave the institutional use of the two-storey building open.
