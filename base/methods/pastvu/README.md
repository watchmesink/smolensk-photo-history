# Which PastVu record to display

[Review log](review.csv) · [Pair evidence](../../pastvu-pairs.csv) · [Combined map data](../../atlas.csv) · [Issue 41](https://github.com/watchmesink/smolensk-photo-history/issues/41)

The sixteen groups with flags in the initial comparison give nineteen questions. Six concern positions more than 100 m apart, six concern incompatible dates and seven concern compass sectors. Some groups have several questions. Ten date disagreements between pairs reduce to six groups. This review adds **zero exposures**.

A favored interpretation has a separate control. A tentative one depends on assumptions that need another check. Open means there is no useful preference. Use the group key to retrieve all the original cards. The preferred position takes priority for display, followed by the preferred attribution. A date preference selects the publication shown. The date range still includes every year claimed. We omit arrows for disputed positions and for doubtful directions.

A [second pass](second-pass.md) through 27 unconfirmed matches adds one flagged group with two questions, bringing the totals to 17 groups and 21 questions. Both new questions refer to the [liberation marker](#liberation-marker).

## Reproduction

Run these commands from the repository root. The first uses only Python. The others need NumPy and SciPy. They work from numeric measurements, offline.

```sh
python3 base/methods/pastvu/sites.py
python3 base/methods/pastvu/flight.py
python3 base/methods/market/arcade.py
python3 base/methods/east-wall/towers.py
```

All local coordinates are metres east and north from 54.7900° N, 32.0500° E. Multiply longitude differences by 64,328 and latitude differences by 111,320. Bearings run clockwise from north. Pixel origins are at top left. The fits compare hypotheses under specified assumptions. The errors in pixels do not measure accuracy in metres. Map controls use [OpenStreetMap contributors' data](https://www.openstreetmap.org/copyright).

## Oryol

[906532](https://pastvu.com/p/906532) and [1298291](https://pastvu.com/p/1298291) show the same damaged brickwork. The slit to the left of the hood is nearly level with it, as in [1434093](https://pastvu.com/p/1434093). On the comparable side of [Veselukha](https://pastvu.com/p/421570) the slit sits higher, and the merlons are interrupted. The [four controls and tolerance test](../east-wall/towers.md) favor **Oryol**. An unseen facet with the same combination would warrant another check.

## Yamshchina

The points in [232648](https://pastvu.com/p/232648) and [343001](https://pastvu.com/p/343001) are 629 m apart. On the [746 × 479 working copy](https://commons.wikimedia.org/?curid=17791885) the [Volkova tower](https://www.openstreetmap.org/way/98240614) at x 362 is left of the [Dormition Cathedral](https://www.openstreetmap.org/way/114517932) at x 374. The [wall](https://www.openstreetmap.org/way/98240624) runs to the right. Check the stack and tower in [171638](https://pastvu.com/p/171638), then compare the changed order from [387947](https://pastvu.com/p/387947) and [232649](https://pastvu.com/p/232649). Another print appears as [item 4](https://humus.livejournal.com/3461988.html).

[sites.py](sites.py) fits one horizontal scale for each pin, with the optical axis near the cathedral. It assumes small roll and pitch. The pairs on the right skyline are provisionally [Ascension](https://www.openstreetmap.org/way/237393630) and [Resurrection](https://www.openstreetmap.org/way/237393626). The first pin projects Volkova 27 pixels too far right, on the wrong side of the cathedral.

| Camera | RMS over eight marks | Without stack and wall end | Without Ascension | Without Resurrection |
| --- | ---: | ---: | ---: | ---: |
| 232648 | 24.9 | 15.6 | 24.9 | 29.4 |
| 343001 | 6.7 | 2.4 | 7.6 | 7.7 |

Prefer **343001**. The wall endpoint still misses by 18 pixels, possibly because a roof hides part of it. A better survey of the slope or a change in tower identification could move the point.

## Vendor

In [759038](https://pastvu.com/p/759038) and [2657654](https://pastvu.com/p/2657654), the can, small cart and people agree. The tall copy **A1118** in [Aml's index](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) shows more of the upper floors. Find its locator with `python3 tools/catalog.py --overlap P759038`.

Look for four empty windows above the damaged rear block in A1228 and A1467. Check the [arches](https://pastvu.com/p/793988) and [fence](https://pastvu.com/p/301030). The [market fit](../market/arcade.py) with its default five views excludes the vendor. Points RO and RB land near (109.6, 573.8) with a 10.6 m height difference. On A1118 at 423 × 595 the marks are near (68, 39) and (68, 126).

At the far right, faint vertical strips and a narrower top suggest the [mill tower](https://www.openstreetmap.org/way/907664624). Compare [2002124](https://pastvu.com/p/2002124), [303512](https://pastvu.com/p/303512) and the [panorama](https://smolbattle.ru/threads/г-Смоленск-и-Смоленская-область-1941-1943гг.259/page-14#post-1050124). The visible width near y 17 runs approximately from x 395 to 422.

The apparent height to width ratio is 87/27, or **3.22**. Using a 13.25 m tower face at (390, 558), the first-order angular size ratios are 3.11 from Sennaya and 1.32 from Komsomolskaya. Varying the rear block by 20 m east or west and 15 m north or south, its height from 9.5 to 11.7 m and the tower width from 12 to 14.5 m yields 2.01–5.18 and 1.02–1.69 respectively.

This tentatively favors **759038**. The tower touches the crop edge. A full projected width of 52 pixels would bring the observation into the second range. Perspective, a different tower or the wrong rear block could overturn the comparison. Neither direction is adopted.

## Flight

[1346725](https://pastvu.com/p/1346725) and [2259985](https://pastvu.com/p/2259985) place the aircraft 220 m apart. The working frame for [flight.py](flight.py) is 2259985 at 837 × 558. Compare the curved block and L-shaped building in [756015](https://pastvu.com/p/756015) and [411324](https://pastvu.com/p/411324).

| Mark | Intersection in modern street names |
| --- | --- |
| S | Bolshaya Sovetskaya at Smirnov Square |
| G | Bolshaya Sovetskaya at Glinki and Barklaya de Tolli |
| B | Bolshaya Sovetskaya at Kommunisticheskaya |
| T | Bolshaya Sovetskaya at Tukhachevskogo |
| L | Glinki at Kommunisticheskaya |
| P | Pereulok Smirnova at Dzerzhinskogo |
| D | Dokuchaeva at Kommunisticheskaya |
| K | Dokuchaeva at Tukhachevskogo |

The fit uses eight road junctions. Four roof corners are held out on the [House of Party Activists](https://www.openstreetmap.org/way/99413149) and [41/18 Bolshaya Sovetskaya](https://www.openstreetmap.org/way/78357405), with assumed heights of 18 and 19 m.

| Horizontal constraint | Junction RMS, px | Four withheld corners, px |
| --- | ---: | --- |
| 1346725 ± 0.5 m | 18.1 | 30.5, 46.9, 7.1, 15.3 |
| 2259985 ± 0.5 m | 32.6 | 47.7, 54.9, 13.1, 21.7 |
| Free with 320 m prior | 6.6 | 10.3, 6.2, 6.0, 7.6 |

The free fit gives (799, −1034), about 288 m above a level street model, bearing 262°, pitch −19°. Leaving out each junction in turn gives x 784–815 and y −1042 to −1030. Both source pins miss the free estimate. Prefer **1346725**, about 83 m away versus 271 m. Relief, changes to the street edges and an unknown crop limit the result. The month of the 1941 flight is still open.

## Landing

[175236](https://pastvu.com/p/175236) and [1381833](https://pastvu.com/p/1381833) agree on northwest. The [history of navigation](https://drygoi-smolensk.ru/history/sudohodnyiy-dnepr-drevnie-vremena-nachalo-xx-veka-dovoennoe-vremya_10873/) describes landings on both banks. See [print 23](https://humus.livejournal.com/5206660.html), [1381832](https://pastvu.com/p/1381832), [334534](https://pastvu.com/p/334534) and [307580](https://pastvu.com/p/307580) for the ramp, riverbank and [Pyatnitskaya Tower](https://www.openstreetmap.org/way/98240636).

For an opposite landing near (−210, 245), the rays from (−147, 71) and (−351, 60) run about 340° and 37°. Only the first faces northwest. Prefer **175236** provisionally. The ramp may angle along the bank, moorings move and the two direction labels may share one source.

## Spool

The chimney in [341099](https://pastvu.com/p/341099) and [1383929](https://pastvu.com/p/1383929) shifts against the roofs in the [1908 flood view](https://pastvu.com/p/338829). The [factory address](https://exponat-online.ru/object/203833/) points to [4 Staro-Moskovskaya](https://www.openstreetmap.org/way/236241805). The [Smolensk archive description for fund 324](https://gaso-smolensk.ru/f-324-smolenskaja-katushechnaja-fabrika-v-v-gergardi-g-smolensk-1897-1918/) lists accounting and payroll materials. Neither fixes the former chimney. Both positions give plausible northerly rays, about 350° and 331° to the address. A site plan or a second identifiable roof line would discriminate between them.

## May Day

[1161744](https://pastvu.com/p/1161744) cites a 1988 album and associates the workers with Ernst Thälmann in 1925. [2311165](https://pastvu.com/p/2311165) includes more of the placard, railing and row of workers. The [Smolensk museum](https://www.smolensk-museum.ru/novosti/muzeynaya_zhizn/kalendar-istoricheskogo-muzeya-istoriya-pervomaya/) dates the volunteer work on Bolshaya Sovetskaya to May Day **1921**. The [municipal history](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/byvshij-shtab-oktyabrskogo-perevorota/) places the documented visit on 11–12 August 1925. That visit cannot explain a May Day appearance. Prefer the museum's full view. An original caption or evidence of another visit could change the result.

## Old bridge

[355520](https://pastvu.com/p/355520) attributes the photograph to Bogdanov in 1918, citing the IIMK archive and the 2015 book *Возвращение в Смоленск*. See also [print 29](https://photochronograph.net/2016/11/01/smolensk-v-1918-1919-godax/). [1094865](https://pastvu.com/p/1094865) and [1291103](https://pastvu.com/p/1291103) give 1910. The abutment shadow, people at the gate and patches on the water agree. In the [pair table](../../pastvu-pairs.csv), the fine-detail correlation of 355520 with 1291103 is 0.9842. With 1094865 the two correlations are 0.7285 and 0.7115. A shared digital derivative could circulate under both dates. Counting caption votes would be misleading.

The [State Historical Museum's own account](https://blog.mediashm.ru/?p=7957) describes 38 photographs given by Kletnova in 1909–1911, including Smolensk views, with inscriptions on the back and dark green mounts. If that accession contains this exposure, 1918 is too late. We could not verify the connection to [1755872](https://catalog.shm.ru/entity/OBJECT/1755872) or [1755876](https://catalog.shm.ru/entity/OBJECT/1755876). The object pages are leads cited by other sources. A faded or cropped reproduction cannot settle the mount color.

The truss in [an earlier flood view](https://pastvu.com/p/309824) and [a view attributed to 1918](https://pastvu.com/p/370597) gives no decisive construction boundary. [164865](https://pastvu.com/p/164865) shows the opposite side of the gate. The [repair view](https://pastvu.com/p/783755) has its own date uncertainty. The date stays **open**. A dated accession register with the object number or an IIMK negative number and contemporary log would settle much more than another copy.

## Kopytenskaya

[254853](https://pastvu.com/p/254853), [354111](https://pastvu.com/p/354111) and [2353239](https://pastvu.com/p/2353239) give 1871–1883. [1366149](https://pastvu.com/p/1366149) is a postcard version dated 1900–1904. The mounted album print in 2353239 provisionally favors the earlier attribution. Check the [NLR album record](https://rusneb.ru/catalog/000200_000018_RU_NLR_BIBL_A_016316633/) and [State Catalog 46362850](https://goskatalog.ru/portal/#/collections?id=46362850) against the binding and original mount. The album dates reported in descriptions still need verification.

## Monument

[482682](https://pastvu.com/p/482682), [1386299](https://pastvu.com/p/1386299) and [2452108](https://pastvu.com/p/2452108) share the same tree crowns. Verify the 1872 attribution against [GIM 2125982](https://catalog.shm.ru/entity/OBJECT/2125982) and the later interval against [State Catalog 46362764](https://goskatalog.ru/portal/#/collections?id=46362764). These are catalog leads. An album assembled in 1883 could contain a print from either period. The exposure year stays open.

## Trinity

[745994](https://pastvu.com/p/745994) and [2070619](https://pastvu.com/p/2070619) differ by one year and one compass sector. Compare the three upper openings in [750743](https://pastvu.com/p/750743), [302110](https://pastvu.com/p/302110) and [1408880](https://pastvu.com/p/1408880). Deep shadow can mimic soot. The damaged roofline has no independent date here. Keep 1941–1942. The [Dormition Cathedral](https://www.openstreetmap.org/way/114517932), just left of center, lies about 8° east of north from both points. This favors the **north** sector.

## Square

[460730](https://pastvu.com/p/460730) and [2643158](https://pastvu.com/p/2643158) show identical vehicles and shadows. Compare the [third publication](https://ok.ru/starysmole/album/55424682033177/942276960793). The pair [2643170](https://pastvu.com/p/2643170) and [484785](https://pastvu.com/p/484785) gives 1967 for another frame. The [account of a 1963 flight](https://www.rabochy-put.ru/society/145598-detstvo-na-smolenskikh-zadvorkakh.html) shows why the photographer alone cannot link the sorties. Check a dated negative or flight list in [GASO R-2858](https://gaso-smolensk.ru/f-r-2858-stukalov-aleksandr-afanasevich-fotokorrespondent-gazety-rabochij-put-korrespondent-centralnogo-televidenija-po-smolenskoj-oblasti-zasluzhennyj-rabotnik-kultury-rossijskoj-federacii-02-05-1/). The [cinema](https://www.openstreetmap.org/way/114369837) is well left of center. A tentative flower bed center near (139, −1336) gives rays near 165° and 157°. The 157.5° sector boundary falls between them. Leave date and bearing open.

## Tank

[1132501](https://pastvu.com/p/1132501) and [2239765](https://pastvu.com/p/2239765) show a T-26 covered with signs. The low roof with a raised window strip and a gabled building behind it also appear in [388516](https://pastvu.com/p/388516) and A1387. [261354](https://pastvu.com/p/261354) places the pavilion to the right of the block of flats in a westward view. From the south the [hotel and the avenue](https://pastvu.com/p/2061412) are behind the tank. The pavilion alignment favors **northwest**. The camera should be near the detached track, so the two source positions remain approximate.

## Lion

The child and the lion in [1330689](https://pastvu.com/p/1330689) and [1674912](https://pastvu.com/p/1674912) are beside the approach to the [stag](https://www.openstreetmap.org/node/1136509971). The [wider summer view](https://ok.ru/smolenskgu/album/976267483672/982478309400) shows the pair of lions with paws toward the approach. Compare the [stag from the north](https://pastvu.com/p/1072862). The lion's front and the fence behind the child suggest a view from the northwest towards the southeast if the sculpture faced north. The two plinths and possible changes to their orientation make this tentative.

## Tower

The bus and figures in [1575571](https://pastvu.com/p/1575571) and [1705489](https://pastvu.com/p/1705489) line up. The [Mokhovaya tower](https://www.openstreetmap.org/way/98345077) stands almost at frame center. Compare [2060026](https://pastvu.com/p/2060026) and [552655](https://pastvu.com/p/552655). From (34, −1310) and (10, −1338) to (200, −1279) the bearings are 79° and 73° respectively. Both favor **east** even allowing a few degrees of framing error.

## Market

In [307049](https://pastvu.com/p/307049) and [2665351](https://pastvu.com/p/2665351) the long wall is at left and the ruined gables at right. Compare their order with [2695727](https://pastvu.com/p/2695727) and [301027](https://pastvu.com/p/301027). The double opening over the doorway and the market row in [569089](https://pastvu.com/p/569089) and [502397](https://pastvu.com/p/502397) identify the south side. An eastward view fits the long street perspective. Without a sharper distant landmark the optical axis remains uncertain.

## Liberation marker

[1097309](https://pastvu.com/p/1097309) identifies a 1970 Sovetskaya Rossiya postcard set. [355066](https://pastvu.com/p/355066) cites a 1974 edition. A similarity fit aligns 103 of 104 correspondences across the two prints, including 84 in the bottom third of the first frame. See [the record pair](second-pass.csv). The [city history](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/pamyatniki/pamyatnyj-znak-v-chest-osvoboditelej-smolenska-ot-nemecko-fashistskih-zahvatchikov/) places the unveiling in 1967. If the earlier edition is correctly identified the picture already existed by 1970. Prefer that reference, keep both original ranges (1968–69 and 1972–73) and check the imprints before assigning a narrower date.

The [marker](https://www.openstreetmap.org/node/10636707519) at 54.779557, 32.043458 is roughly 7–8 m from the two pins. A change of only 3 m in camera longitude can switch the nominal sector. Both N and NE remain plausible. The grouped view shows no arrow.
