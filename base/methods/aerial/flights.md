# Which aerial views can we date?

The [Soviet air views album](https://ok.ru/smolenskgu/album/55107989930008) mixes periods. Three previously undated prints have recognizable locations. For one of them the building history points beyond the 1979 cutoff. The other two could also be later. **None of the three enters the count.** The estimated cameras below let another researcher compare them with dated publications.

## Reproduce the positions

Run `python3 base/methods/aerial/postwar.py` from the repository root with NumPy and SciPy installed. [The observations](postwar.py) use 506-pixel-wide copies. The top left corner is (0,0). The [model](../station/geometry.py) uses metres east and north of 54.7900, 32.0500 with estimated heights. Buildings withheld from each fit appear in the final dictionary. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

| Print | Marks | Estimated x, y and azimuth | RMS distance on the photograph | Check |
|---|---:|---|---:|---|
| [905318208024](https://ok.ru/smolenskgu/album/55107989930008/905318208024) | 12 | 226, −931 at 347° | 5.0 px | Clock House, looking north along Bolshaya Sovetskaya |
| [905318181400](https://ok.ru/smolenskgu/album/55107989930008/905318181400) | 11 | −131, −924 at 324° | 9.2 px | Drama theater and House of Soviets |
| [905318208280](https://ok.ru/smolenskgu/album/55107989930008/905318208280) | 14 | 392, −514 at 338° | 4.2 px | Cathedral Hill with the river beyond |

RMS is the root mean square distance between marked and projected points. It gives the agreement within each fit. Lens choice, height estimates, image cropping and present-day geometry also affect the estimated positions.

### Clock House

Compare the rounded corner, open turret and arched passage on Lenina with [street level](https://pastvu.com/p/595897). The [library](https://pastvu.com/p/460734) faces the turret across the street. Use [the clock corner](https://www.openstreetmap.org/way/237393582), [the western wing](https://www.openstreetmap.org/way/237393579) and [the opposite library](https://www.openstreetmap.org/way/237229956) for the foreground.

The tall white building cut off by the **left edge** is decisive. The southeast roof edge of [the trade union building at 13A](https://www.openstreetmap.org/way/237393573) projects to (36,150) and its base to (66,230). Omitting the western end of the foreground row and the arch gives (37,147) and (66,227). The eastern annex and parapet introduce some uncertainty. The main blank end wall is at about x=50–85 in the print.

[The street history](https://journal.smolensk-i.ru/324/04/) dates the nine-story block set back from the street to **1980**. The structure already appears full height. A shell could predate completion. We cannot assign the exposure to 1979 on that possibility alone. The [present building at 15A](https://www.openstreetmap.org/way/99190299) would appear much farther right. The more distant apartment-like tower with two stacks of balconies sits in the direction of [Kozlova](https://www.openstreetmap.org/way/237393604). Its identification remains open.

### Theater

Compare [the square during the monument works](https://pastvu.com/p/460601), [the 1968 view](https://pastvu.com/p/460606) and [the 1980–1982 pass](https://pastvu.com/p/509717). The pedestal area, trees and light oval roof in the undated view differ from the 1967 scene. Shadows alone cannot establish whether the small feature at the pedestal is the statue. The flight direction differs from the 1967 pass.

[The theater archive](https://theatre-museum.ru/theater/18714) dates major rebuilding to **1979–1981**. A [local account](https://smolensk-i.ru/society/culture/progulki-po-smolensku-chast-chetvertaya_637969) mentions a two-story gallery connecting the [theater](https://www.openstreetmap.org/way/237393605) and [House of Soviets](https://www.openstreetmap.org/relation/1408050). The relevant gap projects near (288,119), in shadow and partly obscured by the stage block. Fitting the administrative building alone shifts the camera about 59 m and the gallery check to (291,108). The dark roofing and apparent link do not establish which year of the works this is.

### Cathedral

Compare [the 1960s view from the other side](https://pastvu.com/p/461411). The [belfry](https://www.openstreetmap.org/way/98240595) in the undated photograph lies to the left of the [cathedral](https://www.openstreetmap.org/way/114517932). The road bend, [long foreground building](https://www.openstreetmap.org/way/237229843) and [bridge](https://www.openstreetmap.org/way/78353538) constrain the angle. A [municipal table, page 20](https://www.smoladmin.ru/files/1460/sgi_17_0037.pdf#page=20) dates the bridge to 1961. This gives a lower bound.

The grid of dark openings at x≈390–477 across the river is too far right to match [the school](https://www.openstreetmap.org/way/78390206). A building in the [former linen mill area](https://www.openstreetmap.org/way/78390193) comes closer, though even its calculated western edge misses by about 25 pixels. The [plant history](https://www.rabochy-put.ru/society/42440-zhizn-i-smert-lnokombinata.html) describes later changes to the site. Dropping the road and bridge marks shifts the camera about 62 m. Neither a specific historic footprint nor a construction year follows from the window grid alone.

## Wartime controls

- In [the wing view](https://ok.ru/smolenskgu/album/935071315992/5381852493080) the wing fills the upper right, two piers stand clear of the water and the further crossing is partly visible. [711088](https://pastvu.com/p/711088) shows a closer alignment of the two banks in the distance and a much more conspicuous diagonal at the broken span. The cathedral almost touches the left edge. [604749](https://pastvu.com/p/604749) looks down past a strut at a more continuous deck. Check [the break](https://pastvu.com/p/289186) against [the replacement](https://pastvu.com/p/768048). The different angles limit any dating by repair state. Two editions of the wing view already share **O5381852493080**.
- [СОМ 18696/17](https://goskatalog.ru/portal/#/collections?id=6611929) describes bridges and questions the camera platform. The 5.6 × 8.6 cm format and title also allow an elevated land view like [359730](https://pastvu.com/p/359730). Without the wing, a skyline or a crop match, the inventory alone gives no new exposure.
- [2-102636](https://photo.rgakfd.ru/photo/264350) has a damaged low building on the left of a narrow street, an angled high wall across it and a further long block at right with a recessed end. At 855 × 534 the left cornice is nearly level across x=185–307. The opposite frontage changes direction near (463,353) and rises to the right. Try [the wartime junction](https://pastvu.com/p/408803) on [the Dokuchaeva plan](../vertical/). The [court](https://pastvu.com/p/301295) and [library](https://pastvu.com/p/338457) have different window patterns and the right wing continues across the expected mouth of the cross street. The oblique view has no matched fourth corner. [The archive's exact author entry](https://photo.rgakfd.ru/object/39094) returned only this item. Neither the street nor another city is established.
- The [EtoMesto index](https://etomesto.com/map-smolensk_aero-photo/) gives **23 June 1941, 19 August 1943 and 7 October 1943**. The first date predates occupation and the last follows liberation. [The western survey](https://pastvu.com/p/2584869) has north at the bottom and a September–October range. Its footprint does not establish a common parent for [the two eastern details](../vertical/). Their frame numbers remain unknown.
