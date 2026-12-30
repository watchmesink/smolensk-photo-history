# Oryol or Veselukha?

[PastVu 1298291](https://pastvu.com/p/1298291) calls the tower Veselukha and links to [State Catalog 28047290](https://goskatalog.ru/portal/#/collections?id=28047290). [PastVu 906532](https://pastvu.com/p/906532) calls it Oryol and cites a [postcard listing](https://www.delcampe.net/fr/collections/cartes-postales/russie/ru-214000-smolensk-stadtmauerturm-mit-dneprtal-407657859.html). Both show identical chipped bricks and shadows between the merlons. They count as one exposure, with pins 393 m apart. We kept both captions. The visible openings favor **Oryol**.

## A test using two openings

Find the dark opening under the pointed hood below the paired vertical slots. Compare it with the narrow slit to its left. On the south side of Veselukha that slit sits visibly higher. A large gap also interrupts the parapet above it. The postcard shows an almost level slit and intact merlons there.

Read the distance left in units of one interval between the centers of neighboring pairs of slots. Read the vertical displacement in units of one slot height. Positive values mean the small slit is lower. The last two columns allow every measured coordinate to move independently by up to three pixels in the working sizes recorded in [towers.py](towers.py).

| View | Left | Down | Left range | Down range |
| --- | ---: | ---: | ---: | ---: |
| [Oryol, 1434093](https://pastvu.com/p/1434093) | 1.41 | +0.25 | 1.17 to 1.71 | +0.09 to +0.47 |
| [G044a, guidebook, printed p. 79](https://www.etomesto.com/map/smolensk/1957/smolensk1957.pdf#page=44) | 1.44 | +0.15 | 1.26 to 1.64 | +0.03 to +0.30 |
| [Veselukha, 421570](https://pastvu.com/p/421570) | 0.73 | −0.82 | 0.54 to 0.97 | −1.16 to −0.57 |
| [A0269, Aml's album, no. 269](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) | 0.71 | −0.95 | 0.59 to 0.86 | −1.17 to −0.77 |
| 906532 | 1.43 | +0.10 | 1.30 to 1.59 | +0.01 to +0.20 |
| 1298291 | 1.46 | +0.13 | 1.32 to 1.63 | +0.04 to +0.23 |

The 1957 guide labels G044a Veselukha. The two openings at the base, the two lower pointed windows and the sloping line in the brickwork agree with the south side of [Oryol](https://www.openstreetmap.org/way/99413083). Check [the wider approach](https://pastvu.com/p/438401) and [another view](https://pastvu.com/p/421571). The September 1941 [museum record 208427-152](https://nat.museum-digital.de/object/1082321) names Orjolturm and may reproduce 1434093. We give it no extra weight.

These ranges test only the reading of the marks. A different facet, a repair or a mistaken correspondence could change the result. A useful counterexample would be another side of Veselukha with the same slit, hood and intact parapet as the postcard. See [issue 41](https://github.com/watchmesink/smolensk-photo-history/issues/41).

## Where was the photographer of A0269?

The soldier, the tree and the break in the parapet identify a separate view. Run `python3 base/methods/east-wall/towers.py` from the repository root with NumPy and SciPy installed. This second test uses horizontal coordinates in two views at 380 pixels wide. Use the edges of the tower, the central opening and ten vertical slots. The model approximates [Veselukha](https://www.openstreetmap.org/way/99413191) by a regular 16-sided tower with a starting radius of 9.75 m. Offsets in metres are east and north from 54.79° N, 32.05° E. Angles run clockwise from true north.

| Assumed outward direction of the central face | East | North | Camera bearing |
| ---: | ---: | ---: | ---: |
| 169.5° | 967 | −61 | 2° |
| 192° | 951 | −57 | 24° |
| 197° | 948 | −55 | 28° |
| 214.5° | 937 | −47 | 46° |

The 192° fit puts the camera about 44 m from the tower center, about three metres east of [the wall](https://www.openstreetmap.org/way/117507983). Dropping subsets of marks moves the estimate by less than three metres. Choosing either adjacent facet moves the observer away from the walkway. The published estimate (948, −56), 28°, assumes the photograph was taken on that raised path. The 20 m band is a working allowance. The facet, camera distance and lens assumptions remain uncertain. Compare [916987](https://pastvu.com/p/916987) and [1222255](https://pastvu.com/p/1222255) for context.

Tower and wall geometry © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
