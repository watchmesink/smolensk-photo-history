# A disputed building in two photographs from May 1943

The Russian State Film and Photo Archive describes both [П-2906](https://photo.rgakfd.ru/photo/1199626) and [П-2907](https://photo.rgakfd.ru/photo/1199926) as views of the former city party committee, «здание бывшего горкома партии». The best match we found is the prewar **military hospital at 15 Ulitsa 12 Let Oktyabrya**, on Pokrovskaya Hill. The photographs establish a likely address. The history of the building’s occupants still needs separate evidence.

## What to check

- The [front](https://photo.rgakfd.ru/photo/1199926) has a tall recessed portal with two square supports, a low fourth story above a broad cornice and two projecting ends. Compare the entrance from [almost straight ahead](https://pastvu.com/p/1212209) and [the opposite direction](https://pastvu.com/p/347585). Each photograph shows a different amount of the wings and doorway.
- The [rear view](https://photo.rgakfd.ru/photo/1199626) has a short wing to the left, a curved bank of tall windows above a low shed and a much longer wing beyond it. The architectural description in [PastVu 1212209](https://pastvu.com/p/1212209), citing the 2001 Smolensk volume of *Свод памятников архитектуры и монументального искусства России*, places a three-flight staircase in the rounded middle wing. Compare the [E-shaped footprint](https://www.openstreetmap.org/way/78409455) and the [heritage listing](https://ru.wikivoyage.org/wiki/%D0%9A%D1%83%D0%BB%D1%8C%D1%82%D1%83%D1%80%D0%BD%D0%BE%D0%B5_%D0%BD%D0%B0%D1%81%D0%BB%D0%B5%D0%B4%D0%B8%D0%B5_%D0%A0%D0%BE%D1%81%D1%81%D0%B8%D0%B8/%D0%A1%D0%BC%D0%BE%D0%BB%D0%B5%D0%BD%D1%81%D0%BA%D0%B0%D1%8F_%D0%BE%D0%B1%D0%BB%D0%B0%D1%81%D1%82%D1%8C/%D0%A1%D0%BC%D0%BE%D0%BB%D0%B5%D0%BD%D1%81%D0%BA_%28%D0%97%D0%B0%D0%B4%D0%BD%D0%B5%D0%BF%D1%80%D0%BE%D0%B2%D1%81%D0%BA%D0%B8%D0%B9_%D1%80%D0%B0%D0%B9%D0%BE%D0%BD%29) under 671510210870005.
- A weakness is the use of today's footprint. The building was converted to housing after the war. A line from the proposed eastern camera now crosses the [building at 7 Frunze Street](https://www.openstreetmap.org/way/113074815). Its footprint in 1943 is unknown. A period site plan showing an obstruction or different wing dimensions would be useful evidence against this reconstruction.

## Reproduce the estimates

Run the following command at the repository root with Python, SciPy and NumPy. It uses 61 numeric observations, runs offline and reads no images.

```sh
python3 base/methods/hospital/reproduce.py
```

[The model](reproduce.py) shares the [station example’s projection code](../station/geometry.py) and [coordinate convention](../station/#reproduce-the-test). In an observation like `P19:109,73`, the number selects the zero-based vertex from the local footprint in the script. The pair gives pixel coordinates from the upper left. Suffixes mark heights, including `b` at the base, `a` below the attic and `r` above the main roofline. An optional third value multiplies the error allowance.

| Archive photograph | Direction | Shift without the two PastVu views | Shift without the end of the south wing in the rear view |
|---|---:|---:|---:|
| П-2907, front | 202° | 4.4 m | 0.6 m |
| П-2906, courtyard | 143° | 2.4 m | 10.3 m |

These shifts measure sensitivity to assumptions. They do not measure error against a surveyed position. Search [photos.csv](../../photos.csv) for `R1199926` and `R1199626`. The two archive references stay attached to the original records.
