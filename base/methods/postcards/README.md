# How to compare the occupation postcards

The [museum index](../../museum-index.csv) contains **79 records** to check together. They include 23 prints in СОМ 13282, 18 in СМЗ КП 35776 and two runs of 30 and 8 in СОМ 14948. Some are reproductions made decades after the war. Matching inventory positions can identify candidates, but they do not prove that the images match.

For example, the German [view of the bridge](https://ok.ru/smolenskgu/album/55711652970520/870670144280) shows Lower St Nicholas Church on the opposite bank. The title of [13282/11](https://goskatalog.ru/portal/#/collections?id=6609706) suggests a view *from* that church. The name alone could put the camera across the river.

## Start with one question

| Subject | Records to compare | What to check |
| --- | --- | --- |
| River and northern districts | [13282/1](https://goskatalog.ru/portal/#/collections?id=6609358), 35776/5, 14948/109 | [The numbered print](https://ok.ru/smolenskgu/album/55711652970520/870848855064) shows a low wooden crossing, a pale gable at left and the spire and domes at Gorodyanka. In [a view from farther up the bank](https://pastvu.com/p/1253831) the churches appear much farther right relative to the bridge. The estimated position for the print is A0078. Check the museum print independently. |
| Washing by the bridge | [13282/2](https://goskatalog.ru/portal/#/collections?id=6609190), [35776/9](https://goskatalog.ru/portal/#/collections?id=9038125), [14948/106](https://goskatalog.ru/portal/#/collections?id=6610631) | [Print 2](https://ok.ru/smolenskgu/album/55711652970520/870848854808) and [PastVu 1283497](https://pastvu.com/p/1283497) share the people, truss and reflection. [290322](https://pastvu.com/p/290322) shows another bridge. |
| Bombed printing works | [13282/8](https://goskatalog.ru/portal/#/collections?id=6609808), 14948/100 | Compare the shape of the collapsed stair and the truck beside the tank on [the postcard](https://ok.ru/smolenskgu/album/55711652970520/871127803416) and [430035](https://pastvu.com/p/430035). In [1485758](https://pastvu.com/p/1485758) the tank is seen end-on and the vehicles are different. |
| Church west of the center | [13282/10](https://goskatalog.ru/portal/#/collections?id=6609531), [35776/7](https://goskatalog.ru/portal/#/collections?id=9037948), 14948/90 and /113 | The first description names St Michael. [Print 10](https://ok.ru/smolenskgu/album/55711652970520/870670144536) matches [St John the Theologian](https://pastvu.com/p/327797). Check the doorway, belfry and branches. The inventory may describe a different print. |
| Ruins framing two churches | [13282/12](https://goskatalog.ru/portal/#/collections?id=6609346), [35776/2](https://goskatalog.ru/portal/#/collections?id=9037963) | The second description gives names missing from the first. On [print 12](https://ok.ru/smolenskgu/album/55711652970520/870670144024) the pointed spire is on the left of two domes. Compare the [south side](https://pastvu.com/p/2354865) and [a view across the river](https://pastvu.com/p/302115). The pin identifies the churches. The ruined building around the photographer is unresolved. |
| Tower through a doorway | [13282/14](https://goskatalog.ru/portal/#/collections?id=6609831), 35776/11–12 and /15, 14948/92 and /286 | [Print 14](https://ok.ru/smolenskgu/album/55711652970520/870670143768) shows Oryol from the south. The other description mentions a view of Veselukha from Pozdnyakova. Test the narrow slot at the top and the bar crossing the opening. |
| Two churches to distinguish | [13282/19](https://goskatalog.ru/portal/#/collections?id=6609552), [35776/18](https://goskatalog.ru/portal/#/collections?id=9038625), 14948/105 | Compare the [twin towers of Transfiguration Cathedral](https://pastvu.com/p/405414) and the [smaller St Anne church](https://pastvu.com/p/783754). Do not infer the number of [this print](https://ok.ru/smolenskgu/album/55711652970520/870848853784) from the neighboring entries. |
| Nikolsky Gate | [13282/20](https://goskatalog.ru/portal/#/collections?id=6609579), 35776/8, 14948/102 | [256699](https://pastvu.com/p/256699) and [756191](https://pastvu.com/p/756191) repeat [one postcard](https://ok.ru/smolenskgu/album/55711652970520/870628913176). [1434046](https://pastvu.com/p/1434046) has different traffic at the opening. |

## Look up related copies

```sh
python3 tools/catalog.py --series 13282/1-23
python3 tools/catalog.py --series 35776/1-18
python3 tools/catalog.py --series 14948/85-114
python3 tools/catalog.py --series 14948/286-293
```

The bibliography column points to a print or another record to test. Record a match only when a source or a comparison of the actual composition supports it. The original museum title and proposed comparison remain separate even when they disagree. Do not copy the date of the print onto the original negative. The German photograph numbers, museum accession numbers and album order each follow their own sequence.
