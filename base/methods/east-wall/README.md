# A cropped postcard of the eastern wall

[Postcard 4112](https://ok.ru/smolenskgu/album/904295032600/907374531352) shows a person by a path, several firing slits and a short section of wall. Neither tower is visible in the crop. The caption identifies the fortress. The proposed location is the [curtain wall between Veselukha and Pozdnyakova towers](https://www.openstreetmap.org/way/117507983).

## Which side of the bend?

Look at [the view towards Pozdnyakova](https://pastvu.com/p/1367052) and then at [the opposite direction](https://pastvu.com/p/531123). Look for a pair of damaged merlons, a vertical crack, two adjoining pale patches and a lower opening under their join. The first direction preserves the order seen on the postcard. The nearer part of the wall flares to the right by a change in slope. The large patch of tree canopy alone is a poor landmark.

[PastVu 401551](https://pastvu.com/p/401551) places the broken merlons relative to the square tower. The change in slope is also visible in [RGAKFD record 264596](https://photo.rgakfd.ru/photo/264596) and [War Album 165552](https://waralbum.ru/165552/). The foreground cross moves against the masonry in different exposures. A copy of the War Album view appears in [PastVu 658103](https://pastvu.com/p/658103). The archival exposure and A0037 are separate entries.

## Reproduce the estimate

Run `python3 base/methods/east-wall/reproduce.py` from the repository root with NumPy and SciPy installed. The script uses the [common camera model](../station/geometry.py), approximate tower dimensions and measured points. No network access or images are needed. Coordinates are metres east and north from 54.79° N, 32.05° E. Azimuth runs clockwise from true north.

The reference photographs constrain the towers and wall. A0226 corresponds to [PastVu 254549](https://pastvu.com/p/254549), S863400 to [401551](https://pastvu.com/p/401551) and W165552 to [658103](https://pastvu.com/p/658103). A0037 and A0807 are numbered views in [Aml’s album](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095). The other control is [PastVu 1233595](https://pastvu.com/p/1233595). See also the [aerial views](../aerial/).

In the 412 × 412 working crop, P is the broken merlon, p marks the lower ledge near the seam, K and k are two proposed correspondences at the bend. The script varies the starting position, the lens assumption and the right-hand seam.

| Right-hand marks, horizontal pixels | Fitted east and north ranges, m | Azimuth | Largest error in the crop |
| --- | --- | --- | --- |
| 387, 398 | 985–994 and −33 to −18 | 215–217° | 15–16 px |
| 329, 320 | 979–987 and −26 to −9 | 211–212° | 24–25 px |

The right edge fits poorly in both cases. Cropping and assumed wall heights have a large effect. The shared model also assumes we identified the correct section. The catalog places the camera approximately east of Veselukha at (986, −26), bearing 215°, with a conservative 100 m band. The spread between fitted positions only captures the changes tested here.
## Looking north from the wall

[Compare the upper openings of Oryol and Veselukha](towers.md) and check the position of A0269. Two copies of a German postcard put the photographer at different towers.
