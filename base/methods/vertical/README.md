# Two places in vertical aerial photographs

The Smolensk journal *Krai Smolensky* published two annotated details. They show different parts of the city. Both pins identify ground features. We left the camera position, bearing and flight number open. The places can be checked more precisely than the dates.

| Detail | Features used | Result when the least predictable point was omitted |
|---|---|---|
| [O5392243656714](https://ok.ru/group/53984550125578/album/54616411537418/5392243656714) | Three bends in Bolshaya Sovetskaya, the junction at Soboleva, two churches and the belfry | The estimate for the Soboleva junction was 19.2 m from its current position. The [fork on the west side of Cathedral Hill](https://www.openstreetmap.org/?mlat=54.788257&mlon=32.052410#map=18/54.788257/32.052410) was within 5.5 m when omitted. |
| [O915805549578](https://ok.ru/group/53984550125578/album/54616411537418/915805549578) | Where Bolshaya Sovetskaya, Dokuchaeva and Rabochiy Lane meet Lenina and Tukhachevskogo | The estimate for Rabochiy Lane at Lenina was 10.3 m from its current position. The lower oval falls over the footprint of [4 Dokuchaeva Street](https://www.openstreetmap.org/way/78357384). |

The first pin marks the fork. The red arrow points to the east side of Bolshaya Sovetskaya about 60 m farther south. The second pin marks the lower oval. It does not identify a historical occupant. Compare the [former church](https://pastvu.com/p/353463) on the other side of the street with the [local account of the neighborhood](https://www.rabochy-put.ru/culture/113227-smolenskiy-zhyul-vern.html).

## Reproduce the check

Run `python3 base/methods/vertical/fit.py` from the repository root. The script uses the Python standard library and the thirteen points in [fit.py](fit.py). It reads no photographs.

- Pixel positions start at the upper left and increase right and down. For Cathedral Hill the square detail is rotated 45 degrees clockwise inside a 558 × 558 square. Its corners fall at the middle of each side. The Dokuchaeva detail is in the published orientation on a 430 × 430 grid.
- The ground coordinates use metres east and north from 54.79° N, 32.05° E. Each row in [photos.csv](../../photos.csv) links the street segments and buildings in `osm_references`. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
- The script estimates a common scale, rotation and shift for each detail. It then omits one point at a time and predicts its location. The errors measure consistency within each set of landmarks. Street realignment, roof height, lens distortion and inaccuracies in the present map can still shift the whole fit.

## What might change the count

The [survey index](https://etomesto.com/map-smolensk_aero-photo/) lists three wartime passes. A [comparison of two other city blocks](https://web.archive.org/web/20260208055535/https://old-smolensk.ru/?p=9999) illustrates how the built-up area changed. We use 1941–1943 provisionally. The dates listed for the survey cannot be assigned directly to either detail.

The details have similar scales but different roof conditions and shadow contrast. The [PastVu photograph with north at the bottom](https://pastvu.com/p/2584869) covers the western part of the center and does not show both marked sites. Check the original margins or a catalog of frame numbers before attributing either detail to a mission. If the two excerpts come from a single frame, merge the publication records. If a parent frame is found on PastVu, count the surviving links as evidence of another publication there. See [issue #36](https://github.com/watchmesink/smolensk-photo-history/issues/36).
