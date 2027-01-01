# Which bridge did the two archives photograph in 1943?

The working identification for both records is **Dzerzhinsky Bridge**, known today as Peter and Paul Bridge. A railway caption in a second collection puts the RGAKFD attribution in doubt. Each pin denotes the crossing. Neither pin gives a camera location. The photographs have different viewpoints.

- [GASO, exhibition page 7](https://gaso-smolensk.ru/wp-content/uploads/2025/05/3.-vozrozhdenie-iz-pepla.pdf#page=7) dates the photograph to **1943**. The date of the newspaper on the same sheet is 29 March 1944. In the photograph, a broken through truss stands in front of a low crossing. Another projection rises from the water farther back. The table below tests the first two crossings.
- [RGAKFD, 0-257387](https://photo.rgakfd.ru/photo/264326) gives **September 1943**. The camera was low. Overhead bracing and exposed triangular frames are visible. The skyline cannot identify the bank. Only the structural comparison below applies.
- [Berlin-Karlshorst, Savin 201305](https://nat.museum-digital.de/object/935281) shows the remains of a **different** crossing. Align the trees, bent railing and ruined buildings below the ridge with [Savin’s gun crew on the same day](https://pastvu.com/p/165690) and [the view from Iron Bridge](https://pastvu.com/p/875150). The camera on the north bank looked southwest at the surviving timberwork of the Pyatnitsky crossing. Compare [the repair from downstream](https://pastvu.com/p/246686).

## Structural checks

| Hypothesis for the broken metal bridge | Test |
|---|---|
| Dzerzhinsky | [The earlier reinforced concrete bridge](https://pastvu.com/p/311986) was destroyed in 1941. [A 1942 reconstruction](https://pastvu.com/p/302115) used metal trusses rising [above the roadway](https://pastvu.com/p/378085). [The bridge was blown up again in September 1943](https://pastvu.com/p/378084). This fits both frames. |
| Iron | On [the reconstructed bridge](https://pastvu.com/p/768048) the deck was on top of the trusses. Check the surviving pieces [in late September](https://pastvu.com/p/1171397) and [the side view from downstream](https://pastvu.com/p/246687). |
| Pyatnitsky | [Diagonal bracing beneath the deck](https://pastvu.com/p/267457), with [a temporary replacement in the autumn](https://pastvu.com/p/246719). This could be the lower crossing in the distance. |
| Western | [This timber bridge](https://pastvu.com/p/521603) is reported lost in the spring 1942 flood. A 1943 identification requires evidence of a later crossing or remaining piles. |
| Railway near Sortirovka | [The long low route across the floodplain](https://pastvu.com/p/332478) differs from the short urban crossings. A [local account](https://ok.ru/group/57096162705457/topic/158420158749489) describes wood in winter 1942–43. Seek a detailed structural drawing or earlier source before ruling it out for RGAKFD. |

## A conflicting railway caption

See the [dated evidence and comparison of the two prints](chronology.md#september-1943-what-the-railway-evidence-can-establish), including a separate [November 1941 crossing](chronology.md) and five leads from the Warsaw Rising Museum.

A [September 1943 leaf from the Tvardovsky album](https://ok.ru/starysmole/album/55583712149529/863581362457) attributes a broken **railway bridge near Rachevka** to the collection of G. A. Sevastyanov. Compare it with [Fyodor Kislov’s 0-257387](https://photo.rgakfd.ru/photo/264326). The left truss sags into a raised right span in both prints. The slope of the first near upright and the amount of the left truss visible before the two top chords overlap differ. They could show the same wreck from separate positions. We have kept the album leaf out of the count. The bridge in Kislov’s print is a disputed site pin.

Three checks could settle the attribution.

1. Look for overhead bracing and a through truss on the crossing near Sortirovka in [January 1942](https://pastvu.com/p/1132506), [during the flood](https://pastvu.com/p/332478) and [from the station](https://pastvu.com/p/1509835). The bridge is too small in these views to resolve the connections. The [1868 print](https://pastvu.com/p/211780) predates the rebuilding.
2. Compare the **deck edge**, railings and attachment of the upright at [Dzerzhinsky](https://pastvu.com/p/378085). A [local history article](https://smolgazeta.ru/history/129078-smolensk-v-gody-okkupacii-smolenskie-mosty.html) describes a ferry near Rachevka on a 1943 plan. Its account of the ferry leaves open the possibility of a railway crossing further upstream.
3. Check [TASS print СОМ 9244/29](https://goskatalog.ru/portal/#/collections?id=6611644) against Kislov’s negative. The caption is close. [The adjacent negative 0-257386](https://photo.rgakfd.ru/photo/255944) shows [troops by the Pyatnitskaya tower](https://pastvu.com/p/246683) and has the same photographer. Adjacent inventory numbers alone cannot establish his route.

## A test using the river bend

Run the optional [offline calculation](reproduce.py) from the repository root. It requires NumPy and SciPy. No images, network connection or external map files are needed.

```sh
python3 base/methods/bridges/reproduce.py
python3 base/methods/bridges/reproduce.py DZ_E DZ_W --half-width 42
python3 base/methods/bridges/reproduce.py DZ_E DZ_W --max-height 16
python3 base/methods/bridges/reproduce.py DZ_E --shift -20 --debug
```

Eleven points follow the left edge of the water in a 339 × 500 working copy, starting from the upper left of the print. We use a central projection onto a flat water surface. The fitted parameters are camera position east and north of 54.79° N, 32.05° E in metres, bearing clockwise from north, height above water in metres, focal length and horizon in pixels, and a small slope correction. The aim is to compare orientations.

Each projected edge point should lie about one half-width from the [modern river centreline](https://www.openstreetmap.org/way/173016321). Other terms check approximate crossing positions, the far span endpoints, the right bank and two points expected to remain on water in the distance. The fitting penalties and bounds are assumptions, including the assumed half-width of 53 m. The solver tries three initial headings. A smaller loss means this model fits better. The losses do not measure statistical confidence.

| Test | East from Dzerzhinsky toward Pyatnitsky | West from Dzerzhinsky toward Western |
|---|---:|---:|
| Default loss | 1.53 | 15.20 |
| Half-width 42 m | 1.34 | 15.32 |
| Half-width 65 m | 2.27 | 15.71 |
| Shift the near observation 20 pixels up the print | 1.61 | 17.03 |
| Camera at most 16 m above water | 7.97 | 24.75 |

The default eastward fit gives **94° and 48 m above water**. The western fit hits the horizon limit. In the other runs, `IR_W` and `IR_DZ` start at Iron Bridge looking toward Pyatnitsky or Dzerzhinsky. `PY_DZ` and `PY_E` start at Pyatnitsky looking toward Dzerzhinsky or Iron. These controls illustrate why the construction of the near span matters even when the curve alone appears plausible.

The best fit would put the camera high above the mouth of the Churilovka. [Modern terrain samples](https://api.open-meteo.com/v1/elevation?latitude=54.792309,54.792192,54.792093,54.793575,54.791734,54.792300,54.792075,54.791806,54.792156,54.792066,54.791653,54.791347,54.791374,54.790332,54.790943,54.792300,54.791833&longitude=32.032962,32.038745,32.036476,32.032978,32.030568,32.030568,32.029325,32.032278,32.031579,32.033677,32.033833,32.033833,32.030413,32.033211,32.031656,32.026060,32.035232) from [Open-Meteo](https://open-meteo.com/en/docs/elevation-api) show little height difference between the fitted site and the river. We have no independent evidence of such a vantage point. A cropped print, different bank outlines or a different identification of the distant low structure could bias the result. Look for an uncropped print, a dated view of this stretch, or a survey of the banks in [issue 11](https://github.com/watchmesink/smolensk-photo-history/issues/11).

River coordinates © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. Terrain values are used only as a coarse cross-check.

## A marked vertical view, held out

A [detail in the wartime album](https://ok.ru/starysmole/album/55583787778073/863581069849) has two white lines and a cross alongside a broken road. Is it a new view?

1. **Place.** Fit the two road ends to the current endpoints of [Dzerzhinsky](https://www.openstreetmap.org/way/78353505) and its [other carriageway](https://www.openstreetmap.org/way/315598498), or to [the crossing at Iron Bridge](https://www.openstreetmap.org/way/78353538). Try both ends up. Measure the distance of nine apparent channel midpoints to the [modern Dnieper centreline](https://www.openstreetmap.org/way/173016321). The river bends sharply to the northwest at Dzerzhinsky. Near Iron Bridge the channel is much straighter.
2. **Publication.** Turn [Aml item 949](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) through half a turn. In the detail near the bend, look for the pale wedge at the water's edge, the broken northern approach and two parallel strips west of the southern approach. This part of the survey appears on the sheet in item 947, associated with [PastVu 2584869](https://pastvu.com/p/2584869). The mark and the crop do not establish another exposure. Keep the match provisional until the frame margins or a second negative become available.

Run `python3 base/methods/bridges/vertical.py` from the repository root. The [standard-library script](vertical.py) uses a 229 × 229 working crop, with the origin at top left. The road endpoints alone set the rotation, scale and shift. The channel midpoints do not influence this initial alignment.

| Crossing | North near top, RMS distance | South near top, RMS distance |
|---|---:|---:|
| Dzerzhinsky | 21 m | 55 m |
| Iron Bridge | 48 m | 55 m |

RMS is the root mean square distance of the nine points from the modern river line. It measures the fit of the channel. The north-up Dzerzhinsky interpretation ranks first in 27 of 27 comparisons with the same perturbation applied to each alternative. These vary scale by up to 15%, rotation by 4° and position along the road by 20 m. The banks and bridge lengths may have changed. The test only compares these two crossings and cannot identify the flight. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

## A different crossing on foot

[The group on the south bank](https://ok.ru/starysmole/album/55583787778073/863581103641) appears twice in that album and also as [a wider print, attachment 13](https://smolbattle.ru/threads/г-Смоленск-и-Смоленская-область-1941-1943гг.259/page-9#post-644802). Match the pale writing panel, path and burnt house to [the north end of the temporary footbridge](https://pastvu.com/p/762964). The crossing used the line of the former wooden Old Bridge, above Iron Bridge.

[The man walking toward the camera](https://ok.ru/starysmole/album/55583787778073/863581046041) is a second exposure. At the far landing the plank walk reaches the edge of a stepped abutment. Compare the small dark opening in the seam with [the southern abutment in profile](https://pastvu.com/p/267447) and [the landing below the cathedral](https://pastvu.com/p/432664). The identification of the bank is provisional. Compare [a different walkway beside the fallen steelwork](https://pastvu.com/p/432666) before using it as a reference.

## Rechecking five Iron Bridge attributions

The [wartime album](https://ok.ru/starysmole/album/55583787778073) gives the period 1941–45. Five photographs initially carried provisional scene pins at Iron Bridge. The [Smolensk collection](../smolensk-collection/) supplied other prints and reverse views. The comparison moved three of the five and left two open to further evidence.

| Photograph and working location | Check in the image | What the comparison excludes |
|---|---|---|
| [063193](https://ok.ru/starysmole/album/55583787778073/863581063193) · [Dzerzhinsky](https://smolensk-production.up.railway.app/?id=O863581063193) | In [B01-025](https://smolensk-production.up.railway.app/archive.html?id=B01-025) the cracked concrete face, fallen cylindrical piece and road end line up with [B05-012](https://smolensk-production.up.railway.app/archive.html?id=B05-012). In the larger opening at right the churches at Gorodyanka are visible. Compare [the end-on view](https://pastvu.com/p/1075223) and [the arch before demolition](https://pastvu.com/p/230321). | The broken underdeck steel truss at [Iron Bridge](https://pastvu.com/p/249227) has a different profile. The folder holding B05-012 also includes unrelated views of the lower timber crossing. |
| [062169](https://ok.ru/starysmole/album/55583787778073/863581062169) · [Eastern, looking toward Rachevka](https://smolensk-production.up.railway.app/?id=O863581062169) | The two color prints [B09-017](https://smolensk-production.up.railway.app/archive.html?id=B09-017) and B00-014 show one exposure. Compare [A1022](https://smolensk-production.up.railway.app/album.html?id=A1022) looking out from between the warehouses. The fork at the other end and the ridge with a tower sit above a timber roadway. | Neither the slopes nor the narrow timber deck fit the [Iron Bridge repair](https://pastvu.com/p/308004). |
| [113113](https://ok.ru/starysmole/album/55583787778073/863581113113) · [Eastern, looking toward Sadki](https://smolensk-production.up.railway.app/?id=O863581113113) | Match the long warehouse, lower light-colored annex and gap to its right on [B09-018](https://smolensk-production.up.railway.app/archive.html?id=B09-018), [B09-015](https://smolensk-production.up.railway.app/archive.html?id=B09-015) and [PastVu 484534](https://pastvu.com/p/484534). The cabs and foreground obstacles change. | The northern end of the Iron Bridge leads to a built-up street. Its 1941 stone abutments and steelwork are missing here. |
| [105689](https://ok.ru/starysmole/album/55583787778073/863581105689) and [143321](https://ok.ru/starysmole/album/55583787778073/863581143321) · possible Iron Bridge | Compare the work fronts in [early November](https://pastvu.com/p/2493026), [late November](https://pastvu.com/p/308004) and [December 1941](https://pastvu.com/p/604836). | A later rebuilding cycle remains possible. Both retain scene pins with no heading. |

The initial local feature check used 151 other records, including 69 nearby PastVu views from 1941–45, in both orientations. No fit retained more than three points at a 2-pixel similarity tolerance on 270-pixel images. That ruled out automatic merging in that set, but said little about the location. The wider collection supplied the missing print matches in [items.csv](../smolensk-collection/items.csv). The three moves change the geography and narrow the possible dates to 1941–42 without increasing the count.

### Other checks

- The [winter road view](https://smolensk-production.up.railway.app/archive.html?id=B01-026) has a long through truss and a shorter end section. The vehicle hides the opposite end. The provisional Dzerzhinsky scene pin uses [the 1942 reconstruction](https://pastvu.com/p/302115). Do not use this tentative attribution as independent evidence for the 1943 Kislov print.
- The [Western file](https://smolensk-production.up.railway.app/archive.html?id=B05-013) also appears as B09-012 in the Eastern folder. The files have the same digest and filename referring to Bolshaya Krasnoflotskaya and Karachevsky Lane. The cut in the approach road and the view over the opposite bank are consistent with the [western crossing](https://pastvu.com/p/2061458). This is a provisional scene pin. The duplicated filename is a single piece of evidence.
