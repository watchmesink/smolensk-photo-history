# How many views of the Kalinin plant?

The Russian State Film and Photo Archive credits both prints to Velikzhanin (Великжанин). We currently count **three probable exposures** across three publications. The dates follow the archive descriptions. A shared location cannot resolve a difference of one month.

| Print | What to check | Catalog treatment |
| --- | --- | --- |
| [0-153451](https://photo.rgakfd.ru/photo/298628), October 1943 | St Michael's Church in the distance, tall stack, water tower above the roof at right | R298628 |
| [ГАНИСО, Р-2736, оп. 1, д. 654, л. 71](https://militera.org/books/pdf/docs/sb_bsd-smolenskaya-oblast.pdf#page=189), item 277 | The church falls outside the crop. Compare the broken roof trusses, small windows and debris in front. | EG548 repeats R298628 |
| [0-155130](https://photo.rgakfd.ru/photo/267398), November 1943 | A clear join crosses the yard. A light figure stands near the road at left. The stack and water tower are in the next panel. | UFR267398a and UFR267398b share the source URL. The thin strip at right remains unresolved. |

## Test a simpler explanation

Could the panorama consist of two enlarged portions of the October print? A crop, rotation and uniform or unequal enlargement can all be modeled with an affine transform. A view taken with the camera turned can also change the apparent scale across the field. A projective transform allows this.

Run from the root with Python, NumPy and SciPy. Both scripts work offline.

```sh
python3 base/methods/kalinin/compare.py
python3 base/methods/kalinin/orient.py
```

[Measurements](ties.csv) give pixel coordinates from the upper left of each print. The October reference is 600 × 384, the regional print 525 × 341 and the full panorama 600 × 195. We used columns 0–263 and 264–508 of the panorama, each with a local origin. The join is slightly oblique. The narrow mark at column 509 could be a crease. We have no separate count for columns 509–599.

The table reports median and 90th percentile prediction errors in October pixels. For each match, fit to all the other pairs and predict the omitted point. The final column compares the local linear scale at the 90th and 10th percentiles of horizontal position along a line at the median height of the matches.

| Print | Pairs | Affine | Projective | Right / left scale |
| --- | ---: | ---: | ---: | ---: |
| Regional | 68 | 0.55 / 0.99 | 0.60 / 0.95 | 0.999 |
| Left | 27 | 1.13 / 2.22 | 0.48 / 1.18 | 1.058 |
| Middle | 41 | 3.67 / 7.06 | 0.72 / 1.41 | 0.846 |

The regional copy fits a simple transformation well. The other panels change scale in opposite directions and show additional parts of the site. This favors two views taken with a turn between them. The case is stronger for the middle panel. SIFT matching and robust homography screening preceded the spacing and selection of the 136 points. The held-out errors therefore describe the retained matches only. Tilted copying, bent paper or a later montage could mimic some of the effect. A dated negative strip or new foreground details could change this count.

## Estimate the viewing directions

Start with [the club](https://pastvu.com/p/644510), [a reverse view](https://pastvu.com/p/512302) and the sight line to [St Michael's Church](https://www.openstreetmap.org/way/238935649) and its [separate bell tower](https://www.openstreetmap.org/way/98043459) across the Dnieper. The bell tower appears to the left of the church. The model uses 21 observations in the October photograph, including the stack and two ruined buildings. The dimensions and positions of the industrial structures are estimates. We still need a plan of the plant from this period.

The fitted camera is near Udarnikov Street, about 1,761 m west and 1,151 m north of 54.79° N, 32.05° E. Projecting each panel center into the October frame gives approximate directions of **198° for October, 185° for the left panel and 210° for the middle panel**. They refer to the displayed portions. They depend on the assumed common station and crop boundaries.

Shifting the assumed stack 26 m either way moves the solution by 19–21 m. Making the near ruin follow the [present building outline](https://www.openstreetmap.org/way/114724846) changes the fit cost from 10 to 41. We leave the individual workshop unidentified and allow a 100 m search radius for all three records. This also allows the photographer to have moved between visits. [The workshop and railway comparison](workshop.md) recovers the stack position from two additional views, tests it against a third and compares the prewar machine shop with the ruins.
