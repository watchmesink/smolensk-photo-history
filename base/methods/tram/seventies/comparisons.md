# Testing the 1970s tram captions

[Issue 52](https://github.com/watchmesink/smolensk-photo-history/issues/52) · [1970s register](cards.csv) · [Postwar album review](../postwar/)

## Amelin family photographs

[1822939](https://transphoto.org/photo/1822939/) and [1822942](https://transphoto.org/photo/1822942/) both credit Sergey Amelin’s family archive. They describe a volunteer work day on Smolyaninova Street. The supplied positions fall on opposite sides of the same straight section of the Popovka line, just southeast of [Poligrafkombinat](https://www.openstreetmap.org/node/1942504532). The present [rail alignment](https://www.openstreetmap.org/way/100978241) runs between [no. 1](https://www.openstreetmap.org/way/101595029) and [no. 2](https://www.openstreetmap.org/way/887904201).

| Card | Direction | Offset from track | Range to track on camera axis | Linked vehicle |
| --- | ---: | ---: | ---: | --- |
| 1822939 | 150° | 2.7 m | 6.6 m | Route 5, [RVZ-6M 77](https://transphoto.org/vehicle/372223/#n442629) |
| 1822942 | 90° | 7.1 m | 12.1 m | Route 1, [RVZ-6M 55](https://transphoto.org/vehicle/372210/#n442616) |

Run `python3 base/methods/tram/seventies/track.py` from the repository root. [The calculation](track.py) projects the two bearings onto the present alignment, treating each source marker as a possible camera. Their origins are 37.4 m apart. The rays cross the track 39.8 m apart. The intersection of their extended axes falls 6.8 m behind the second camera. This fits two views along one work zone. The figures describe the markers, with no allowance for map error or a change to the track after the 1970s.

**Date test.** The listed 1967 car 77 left service on 6 June 1977. The record gives conflicting factory numbers 1167 and 1168. Car 55, factory 2248, entered service in June 1971 and lasted until October 1984. If both cars were in service together, the broad window runs from June 1971 to 6 June 1977. The late-1970s captions would favour the very end of this window. A date in 1978 or 1979 would require a correction. The fleet number alone is ambiguous. A second [RVZ-6M2 77](https://transphoto.org/vehicle/150378/#n148590) appears in [a 1982 film record](https://transphoto.org/photo/1651153/). That film supplies a comparison only. The discussion of 1822939 points to a socket in place of the emblem as a diagnostic feature on the replacement.

The track locations are plausible. The shared work day, actual car model and capture year remain unverified. Keep both records available for map review without crediting two new exposures.

## The Planeta album

[The 1973 Moscow edition](https://armunicat.nla.am/cgi-bin/koha/opac-detail.pl?biblionumber=2007144) and the date of printing on the PastVu records help separate vehicle history from publication history. Both sites cite A. Liepins, *Smolensk*, Planeta, 1973. All three PastVu captions and the three corresponding listing descriptions give 1970–72 as their working range.

| TransPhoto | PastVu | Pin gap | What to check on the PastVu copy |
| --- | --- | ---: | --- |
| [266305](https://transphoto.org/photo/266305/) | [1551876](https://pastvu.com/p/1551876) | 2.7 m | Two vehicles, elevated view past the blue House of Books, one tram cut off at the near edge |
| [266306](https://transphoto.org/photo/266306/) | [1551877](https://pastvu.com/p/1551877) | 13.2 m | Tram on the bend below the Trinity monastery, bell tower left |
| [266307](https://transphoto.org/photo/266307/) | [1556344](https://pastvu.com/p/1556344) | 20.8 m | Red and cream tram behind a blue car at Oktyabrskoy Revolyutsii and Dzerzhinskogo |

PastVu records typesetting on 23 November 1972 and approval for printing on 21 June 1973. [Car 62](https://transphoto.org/vehicle/107972/#n104017), factory 1710, was in service from October 1969. The original contributor confirms 62 in the discussion. The linked [RVZ-6M 1](https://transphoto.org/vehicle/359051/#n418183), factory 2657, began service in July 1973. That public-service identification conflicts with the printing deadline. A different [MTV-82 1](https://transphoto.org/vehicle/360148/#n651263), factory 2370, appears in a [1970 listing](https://transphoto.org/photo/857986/). This proves reuse of the number. It does not identify the second car in the book. Retain the book dates and flag the second vehicle link for verification against a legible original. A later edition would need separate evidence.

## Other newspaper, station and depot candidates

* [857986](https://transphoto.org/photo/857986/) and [461415](https://pastvu.com/p/461415) credit Alexander Stukalov and the *Rabochy Put* archive in 1970. People on a motorcycle at the lower edge, a tram on the left and a view down Gagarina Avenue fit the discussion and a 19 m gap between pins. The two numbers 72 and 1 cannot both be read in the available PastVu crop.
* [1539867](https://transphoto.org/photo/1539867/) and [1444685](https://pastvu.com/p/1444685) cite the same tram museum and [forum page](https://forum.smolensk.ws/viewtopic.php?f=59&t=75938&start=900). The latter shows car 33, people fitting a turnout, a fence to the left and a raised building behind them. The work connected Nakhimova Street with Dzerzhinskogo. The caption correction distinguishes the connection from the later lifting of the old line. The November 1972 service start of [car 33](https://transphoto.org/vehicle/359063/#n418195) fits the 1972–73 range. The source markers differ by 16.5 m.
* At the station the [larger print](https://ok.ru/smolenskgu/album/55094327705624/848903516696) and the [lower panel in volume II](https://ok.ru/smolenskgu/album/55108715806744/902126563096) share the station towers, another tram at left, pedestrians and a pole against the station entrance. The mid-1950s caption on the page belongs to its **upper** panel. [1846060](https://transphoto.org/photo/1846060/) is a candidate reproduction. If it shows the linked car 33, the known operating range is November 1972 to 25 October 1984. The location is usable as a lead. The upper date remains open.
* Check the three display photographs separately. [1917105](https://transphoto.org/photo/1917105/) links to car 2 in service from October 1976 to May 1988. [1917106](https://transphoto.org/photo/1917106/) links to car 59 in use until February 1984. A banner about the 25th party congress mentioned by a commenter supports a lower date in 1976. [1917107](https://transphoto.org/photo/1917107/) links to car 31 retired on 22 October 1980. None establishes a latest date of 1979.

The 1970s listing checks used text, publication credits, dated fleet records, existing comparison copies and map geometry. They supply reasons to prioritize or question pairings. Direct exposure matches would require comparisons of both prints. The [1970s review layer](cards.csv) retains these as leads. No film or unresolved date enters the photograph count.
