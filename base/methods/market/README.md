# A portrait at the Lower Market

The lower photograph on [PDF page 468 of Boris Menshagin’s memoirs](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=468) shows a local policeman in 1942. The caption places him at the Lower Market. Look above his head in **M468b**. A small white tower has a projecting roof, two rows of three openings, a ledge below and a pole to the left. Where was it?

The [wide photograph in post 1050124](https://smolbattle.ru/threads/г-Смоленск-и-Смоленская-область-1941-1943гг.259/page-14#post-1050124) (**S779054**) shows the same features. The two towers in this view have very different outlines. The taller one on the right has vertical strips of windows and a narrower top. Compare the [linen mill tower](https://pastvu.com/p/303512) and the [mill from the west](https://pastvu.com/p/2002124). The small building's function is unknown.

- The notice board, paired poles and pointed gable in [another view of the market](https://pastvu.com/p/301030) place the crowd on Sennaya Square, today's Kolkhoznaya Square. A different alignment of the sign and roofline distinguishes the exposures.
- In the two views from further west along the street, [P301027](https://pastvu.com/p/301027) and [P2695727](https://pastvu.com/p/2695727), the smaller tower appears to the **right** of the mill tower. The switch constrains the line of sight.
- [P1201013](https://pastvu.com/p/1201013) looks back over the mill garden. A small light patch in the square is a possible reverse view. The copy available for this check is too small to resolve the six openings.

## Reproduce the estimate

From the repository root with Python, NumPy and SciPy installed, run

```sh
python3 base/methods/market/reproduce.py
```

The script uses numeric observations and the [station projection code](../station/geometry.py). The local origin is 54.7900° N, 32.0500° E. Distances are in metres, with positive x east and positive y north. The footprints of the [tall tower](https://www.openstreetmap.org/way/907664624), [main mill](https://www.openstreetmap.org/way/114015377) and [building on the garden side](https://www.openstreetmap.org/way/78390156) set the scale. Heights, vanished buildings, lens parameters and the tiny white patch are estimates.

The numeric observations are in different working crops of the source photographs. Origins are at the top left. The two street views were measured on alternate prints, A0086 for P301027 and OK album 207, item 4 for P2695727. Neither street view counts as an addition.

| Photograph | Working size | What to check |
|---|---:|---|
| S779054 | 1200 × 804 | Short roof between x 563 and 633. Ventilation openings near (592, 310). Tall tower near (891, 245). |
| M468b | 497 × 715 | The near roof edge is cropped. Use the ledge, openings near (258, 74) and pole. |
| P301027 | 514 × 323 | Tall tower near x 80 and short tower near x 164. |
| P2695727 | 229 × 229 | Tall tower near x 91 and short tower near x 113. |
| P1201013 | 246 × 164 | Test the small object near (148, 81) against the two buildings and windows below it. |

In the output, H marks the mill tower, W the small tower, P the pole and N the gable. The lower-case suffixes l, r and k identify successive corners in the street view. We and Wez are the proposed top and base on the opposite side. A, B, C, D, F and J are building corners. Changes in each camera position under alternative fits are given in metres.

The short tower fits near **(86, 525)**. The wide view fits near **(−7, 490)** facing about **70°**. The portrait fits near **(58, 509)** facing about **60°**. Dropping the distant facades moves the portrait camera by about 19 m. Omitting the pole moves it by 2 m. The 50 m bands in the catalog allow for uncertainty in the historic survey and framing. They are estimates.

There is a useful discrepancy. With both marks on the small object withheld from the elevated view, the model predicts the top at (141, 82), about seven pixels left of the proposed object. Omitting the pole, gable and facade ties as well moves the prediction to (149, 81). Both tests use the same approximate initial dimensions. The second fit has fewer constraints. A detailed site plan or a second view from the north could overturn this identification. Keep the portrait's position provisional.

For related work on the [Hagen market series](https://github.com/watchmesink/smolensk-photo-history/issues/7), compare the [market on Tenishevoy Street](https://pastvu.com/p/400478) before assigning an uncaptioned scene. A crowded square and a German sign alone do not identify the market.
