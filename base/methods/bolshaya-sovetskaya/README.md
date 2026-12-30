# Five street photographs in May 1943

The archive captions identify Smolensk. The proposed street and camera position come from the buildings in the background. The five photographs show different pedestrians or different moments. Each can be checked independently by its archive number.

| РГАКФД | What connects it to the street | Approximate direction |
|---|---|---:|
| [П-2916](https://photo.rgakfd.ru/photo/1199962) | Woman carrying a net bag. Beyond the near corner, a canopy to the left of an arch and two balconies one above the other to the right. | 189° |
| [П-2917](https://photo.rgakfd.ru/photo/1200224) | Two boys. Three window axes, a chipped opening and a raised grate at the foot of the wall. The corner is at the far right. | 172° |
| [П-2918](https://photo.rgakfd.ru/photo/1200234) | Basket and milk can. The grate with its damaged border and the patch of facing between the windows connect this view to П-2917. | 168° |
| [П-2919](https://photo.rgakfd.ru/photo/1200236) | Women with a coil of rope and a sack. Window reveals match П-2917. At the right, the same corner returns. | 172° |
| [П-2920](https://photo.rgakfd.ru/photo/1200238) | Two women walking away. Both the near window and the entire far doorway are visible. The sign and pruned tree line up with П-2916. | 184° |

## Identification

Walk south along the east side of Bolshaya Sovetskaya. The first building is the [former Merchants’ Assembly](https://www.openstreetmap.org/way/237229956), then a library. Check [the six openings and chamfered corner](https://pastvu.com/p/246722), the [earlier street front](https://pastvu.com/p/1142919) and [the change from doors to windows in 1927](https://gudvill.com/blog/nasledie-pervyh-predprinimatelej/). Compare the cuts in the wall and the pavement at the corner with the [view from the intersection, A0933](../../photos.csv).

Across Lenina is [Lanin’s house](https://www.openstreetmap.org/way/239326010). The [prewar street views](https://pastvu.com/p/931343) show a projecting roof over the entrance on the chamfer and [the paired balconies](https://pastvu.com/p/168240) of the adjoining three-storey building. In the 1943 photographs the projecting entrance roof is missing. Check the [continuation of the facade in October 1943](https://pastvu.com/p/471290). The arch alone is insufficient to identify this intersection.

## Reproduce the position check

Run `python3 crossing.py` from this directory. The script uses the Python standard library, no network and no image files. It approximates the five cameras by a single position with different headings. A mark gives its bearing from a trial position. Subtract the horizontal angle between that mark and the center of the photograph to estimate the camera bearing.

1. Work with horizontal coordinates at a width of 490 px. The upper parts of the frames are sufficient. In the three closer views the window at the left edge is partly out of frame. Its estimated center carries less weight.
2. Use the straight library wall starting at its cut corner. The first window center is about 2.3 m from the corner, then about 3.7 m per bay, estimated from the wall length and six windows. The point across the street lies halfway along the cut corner of the second building. Coordinates are in local meters east and north from 54.79° N, 32.05° E.
3. The starting assumptions allow for an offset of several meters from the facade, an unknown focal length and a door height of about 3.85 m. The 125 px door height is a rough scale. One run omits it. Others vary the window spacing, the door position and the lens.
4. The full fit gives a point about 15 m north of the near corner. When the door is withheld completely, its predicted centers are at x = 247 and 346 px in П-2916 and П-2920. Observations are 213 and 311 px. This discrepancy of about 7% of the width matters. The sidewalk interpretation is consistent at block scale. Small changes in position, uneven ground, cropping and pitch can affect the bearings.

The five entries share a **20 m** uncertainty band. The numerical fit cannot prove a particular standing point. Adjacent П-2915 and П-2921 show other surroundings and were excluded from the fit.
