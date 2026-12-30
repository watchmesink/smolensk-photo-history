# Looking across Krasny Ruchey in May 1943

The four RGAKFD views fit a turn from the eastern edge of Cathedral Hill, near the end wall of the Church of St John the Baptist. The model puts the camera at **54.788105, 32.054866** to the precision used for storage. Keep the existing **20 m search radius**. The attempt to use the white house as a separate check does not justify a smaller radius.

The church across the ravine is [St George’s on Furmanova Street](https://sobory.ru/article/?object=00470). The [other St George’s](https://sobory.ru/article/?object=04118) stood on Pokrovskaya Hill north of the railway. The identification in this calculation matters because removing the Furmanova landmark moves the camera by 11.2 m.

## Read the turn from left to right

| Archive frame | Working size in pixels | Left to right, at mid-height | What changes across the frame |
|---|---:|---:|---|
| [П-2935](https://photo.rgakfd.ru/photo/1200502) | 418 × 600 | 58.9–81.2° | Veselukha Tower above the slope, white house above a dark roof |
| [П-2933](https://photo.rgakfd.ru/photo/1200498) | 414 × 600 | 63.1–86.2° | A steeper angle down to the near roofs, more of the side of the white house |
| [П-2934](https://photo.rgakfd.ru/photo/1200500) | 600 × 421 | 70.7–101.6° | White house cut by the left edge, long building with two rows of windows in the middle |
| [П-2932](https://photo.rgakfd.ru/photo/1200496) | 424 × 600 | 86.1–109.3° | Pozdnyakova Tower on the left and the church with its belfry on the right |

The first two have similar widths and substantial overlap. The different pitch and foreground coverage support retaining both views. Overlap between the ground photographs is constrained by [72 pairs of measured points](overlap.dat), 18 for each of four pairings. The median angular discrepancies expressed as pixels of the working prints range from 0.57 to 1.83 px. These are fitted residuals. They do not measure geolocation error.

## Try to disprove the foreground match

[PastVu 464491](https://pastvu.com/p/464491) supplies another angle on the white house and the two towers. **A1327** in [Aml’s compilation](../../publications.csv) contains the house, the building across the lane, Pozdnyakova Tower and St George’s in a single frame. Adding its 21 measurements to the fit shifts the four-view estimate by 1.7 m. A1327 itself fits at (310.3, −218.5) m, facing 89.1°. Only the initial four views are constrained to share a position.

The [reverse aerial](https://pastvu.com/p/604748), also published as A1008, shows a conspicuously light roof in the lower left. We used one copy, with the wider A1008 border. Check whether it could belong to the white house with the dormer. First project the four eaves and two ridge ends from the ground model **without using those six marks** in the aerial. The prediction misses by 12.7–20.3 pixels on a 475 × 319 working copy. The roof itself is only about 20 pixels long.

Forcing that match moves the estimated centre of the house from (443.8, −169.2) to (434.5, −172.9) m. The fitted roof still misses by up to 6 px. The ground camera moves only 1.7 m. We cannot confirm that this is the right roof. It stays out of the reference fit. A survey identifying the house corners would be more informative.

| Change to the calculation | Ground camera shift |
|---|---:|
| Remove the white house from the ground controls | 0.4 m |
| Remove the aerial | 1.3 m |
| Remove 464491 | 4.4 m |
| Remove Veselukha and the adjacent wall control | 2.5 m |
| Remove Pozdnyakova | 10.0 m |
| Remove St George’s | 11.2 m |
| Increase the initial estimate of the church height from 26 to 31 m | 0.5 m |
| Relax the plateau edge constraint from 6 to 140 m | 9.7 m |
| Suppress the overlap measurements | 6.3 m |

## Three further photographs of St George’s

* [SBY615697](https://sobory.ru/photo/615697), 1942. The belfry overlaps the edge of the dome. Its two visible faces and the wooden porch help separate this from [the 1919 view](https://pastvu.com/p/361488). The fit gives (619.6, −373.4) m, looking 28.5°. Omitting the belfry corners moves it 7.6 m. Use a 50 m search radius.
* [SBY324396](https://sobory.ru/photo/324396), 1941. The cathedral domes show above foliage on the right. [374957](https://pastvu.com/p/374957) has a prominent trunk across the church, [736477](https://pastvu.com/p/736477) has a much wider gap and [291143](https://pastvu.com/p/291143) shows the winter foreground. The working enlargement comes from a 180 × 77 copy. The fit gives (836.4, −335.8) m, looking 285.5°. Dropping the distant cathedral shifts the result 51.4 m. Use a 100 m search radius.
* [SBY334228](https://sobory.ru/photo/334228), 1941. The catalogue attribution, low row of windows and arched opening support the site [at 33A Furmanova Street](https://www.smoladmin.ru/o-smolenske/turizm/interesnyj-smolensk/ulicy-goroda/ulica-furmanova/). The canopy and steps do not independently establish a particular door. Keep only a building pin.

## Reproduce the estimates

Run both scripts from the repository root with Python, NumPy and SciPy. They share the [station projection model](../station/geometry.py) and read no media.

```sh
python3 base/methods/red-creek/reproduce.py
python3 base/methods/red-creek/church.py
```

[reproduce.py](reproduce.py) uses metres east and north of 54.79° N, 32.05° E and heights relative to Cathedral Hill. The first two columns of the overlap file identify the photos in table order, starting at zero. Each row then gives two x, y pairs in pixels from the top left. The parameters for each building are starting values and uncertainties. The four cameras have a soft 0.33 m common-position constraint and similar focal scales. Points A–D and T–Tr describe the candidate house, I–J the opposite facade, V and P the towers and G-prefixed church points include GT (top) and GB (belfry).

[church.py](church.py) uses [the church footprint](https://www.openstreetmap.org/way/99250382), an approximate northeast axis and a separate height model. The marks m, d, b and ct identify the top of the church, the eaves, the belfry and the central cathedral dome. Its inferred dimensions depend on the assumed ground heights and lens geometry. The maps retain rounded bearings and broad search radii.
