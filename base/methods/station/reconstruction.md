# Which building was rebuilt?

The [State Central Museum of Contemporary History of Russia](https://goskatalog.ru/portal/#/collections?id=6927482) has a particularly useful sequence from Smolensk. In the [museum index](../../museum-index.csv), filter `issue` to `61`. These 71 objects in 21 inventories include 44 provisional sites. Eight are direct PastVu sources and one more is tied to PastVu through TransPhoto. One of those eight PastVu pages mentions a **different** print as a comparison.

Use `python3 tools/catalog.py --series 'ГЦМСИР ГИК 34681/184а–г'` from the repository root. Some records omit the prefix. Keep the letters in Cyrillic. The item numbers identify museum objects, not a timeline.

## Three stations in four photographs

| Inventory | Museum date | Identification and independent check |
|---|---|---|
| [34681/184г](https://goskatalog.ru/portal/#/collections?id=8147329) | 1945? | [798851](https://pastvu.com/p/798851) shows the tall arched end and damaged side of the **southern Riga–Oryol station**. Snow is consistent with the contributor’s winter 1943–44 estimate but cannot establish the year. |
| [34681/184б](https://goskatalog.ru/portal/#/collections?id=8146830) | 1946–47 | [785569](https://pastvu.com/p/785569) has a small roof lantern, gable and narrow supports. Compare [the wooden temporary building from the side](https://pastvu.com/p/246718) and [another angle](https://pastvu.com/p/249201). |
| [34681/184а](https://goskatalog.ru/portal/#/collections?id=8147818) | 1953–54 | [785568](https://pastvu.com/p/785568) shows the arched end of the new island station between the two towers. PastVu says July–August 1957. The architecture supports the identification. The year remains disputed. |
| [34681/184в](https://goskatalog.ru/portal/#/collections?id=8147319) | 1953–54 | [785570](https://pastvu.com/p/785570) shows the long platform elevation of the same building. The 1954–55 range on PastVu overlaps the museum range in 1954. There is no independent reason to prefer that year. |

The [opening chronology](https://pech-info.ru/news/kak-menyalsya-glavnyj-zheleznodorozhnyj-simvol-smolenska/) and [description of the two earlier stations](https://drygoi-smolensk.ru/history/tri-vokzala-nemnogo-iz-istorii-zheleznyih-dorog-goroda_13736/) help separate these structures. The later island building has a different footprint. None of the four prints gives the length of the former platform facade required for the [1943 camera estimates](README.md).

[19089/4](https://goskatalog.ru/portal/#/collections?id=5985974) dates a destroyed railway junction to November 1943. PastVu 798851 links it **in the description** while crediting 34681/184г in the source line. Keep November with the junction. Compare [both halves of the October panorama](https://photo.rgakfd.ru/photo/267382), [the damaged wall](https://photo.rgakfd.ru/photo/339700) and [railway troops](https://photo.rgakfd.ru/photo/339808) before narrowing the site.

## From damage to reconstruction

* [34681/1](https://goskatalog.ru/portal/#/collections?id=6927482) identifies the intersection of Lenina and Mayakovskogo. [The city’s street history](https://www.smoladmin.ru/o-smolenske/turizm/interesnyj-smolensk/ulicy-goroda/ulica-lenina/) connects the earlier Malaya Dvoryanskaya with Mayakovskogo. [Prewar](https://pastvu.com/p/233351) and [postwar](https://pastvu.com/p/402097) views constrain the short eastern edge of Blonye. The inventory does not say which corner was photographed. Compare the window in [the damaged corner on the far side of the intersection](https://pastvu.com/p/662120) with GX64_03_58 in [the atlas](../../atlas.csv).
* [34681/2](https://goskatalog.ru/portal/#/collections?id=6927587) names a pharmacology building. [The medical institute in the former Noble Assembly](https://pastvu.com/p/2608472) is a lead. Its departmental use needs confirmation. The **pedagogical** institute is a separate building. [41496/1151](https://goskatalog.ru/portal/#/collections?id=6900264) can be placed there. Two photographs by Mikhail Ozyorsky show the projecting section with a three-part window between arched openings. [Ogonyok no. 42, 1945, p. 7](https://pastvu.com/p/935465) and [the second view](https://pastvu.com/p/1524958) differ in the amount of roof structure in place. The museum’s wording does not select a frame.
* [41496/1150](https://goskatalog.ru/portal/#/collections?id=6899728) says the roof is residential. [Another Ozyorsky construction shot](https://pastvu.com/p/2608470) dates from a later assignment. [41496/1149](https://goskatalog.ru/portal/#/collections?id=6900385) is a better candidate for a comparison by photographer, year and subject. Check the family and the slanting memorial on the right in [715857](https://pastvu.com/p/715857).
* [34681/3](https://goskatalog.ru/portal/#/collections?id=6926917) provisionally points to the southern flour mill. Compare [the demolition](https://pastvu.com/p/2050511), [remaining silo](https://pastvu.com/p/246702) and [later account](https://ok.ru/group/57096162705457/topic/157608091884337). A better test than the generic word “elevator” is the profile of the broken concrete top and its openings. A different silo stood near the linen mill in the north.
* [27141/40](https://goskatalog.ru/portal/#/collections?id=5996837) is credited by [TransPhoto 1669803](https://transphoto.org/photo/1669803/). Compare the tram, tree shadows and pedestrians with [1664028](https://pastvu.com/p/1664028). This is an [indirect match](../../museum-matches.csv). [27141/43](https://goskatalog.ru/portal/#/collections?id=5997007) names residential buildings on the street in 1948. The address and viewpoint cannot be inherited from the 1949 print.

## How far does one location carry?

[47961/114](https://goskatalog.ru/portal/#/collections?id=7459448) is called a city view. Its [credited publication](https://pastvu.com/p/599886) shows the boat landing, bridge and skyline. The print measures 24.3 × 18 cm. [115](https://goskatalog.ru/portal/#/collections?id=7459757) and [116](https://goskatalog.ru/portal/#/collections?id=7459750) have the same generic title but measure 17.8 × 23.8 cm. They could even be alternative crops. Neither record supplies the bridge or skyline needed to place them.

The 1961 celebrations at 47961/129–132 have three wide prints and one tall print. Use earlier street views for comparison. Test the [1955–60 October Revolution procession](https://pastvu.com/p/1663882) separately from the [theatre](https://pastvu.com/p/1908278) and [square](https://pastvu.com/p/1908277) at the 1956 May Day celebrations. A column could pass all three positions. [The final print](https://goskatalog.ru/portal/#/collections?id=7459614) gives the day but no position along the route. All four stay unplaced.

### Reproduce the selection

The [2021 metadata snapshot](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e) includes titles with just a place and building, such as [45094/23](https://goskatalog.ru/portal/#/collections?id=16604292). Searching for a photograph or postcard keyword misses these. Filter by holder, retain the original inventory number and check the title, dimensions and technique. For the early cards see [the three Shein Tower captions](../postcards/tower-captions.md).

```sh
python3 tools/catalog.py --series '34681/184'
python3 tools/catalog.py --series '19089/4'
python3 tools/catalog.py --series '41496/1149-1151'
python3 tools/catalog.py --series '47961/114-132'
```

These comparisons add no new photographs to the atlas. The positions in the review index describe places to check. A unique museum number cannot establish the absence of another publication.
