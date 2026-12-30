# Where is the second tower?

Two photographs in [Amelin’s wartime album](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) show a church beyond a yard. Look up **A1109** and **A1455** in [photos.csv](../../photos.csv). The prints share the distant gable and many roof details. The flagpole and a white chimney in A1109 cover parts of the scene that are visible in A1455. The nearer roof edges also shift against the distant gable. We kept both photographs.

The round window below the drum is visible on the [pre-restoration church of St Michael](https://pastvu.com/p/176271) on **two** sides. In the [view from the south](https://pastvu.com/p/356161) the detached bell tower stands well to the right of the church. In the [early view from the west](https://pastvu.com/p/367395) there is one dominant silhouette. The [view across the outbuildings](https://pastvu.com/p/506147) helps check the height and shape of both towers.

## Check the direction

Run the following command at the repository root. It uses only Python’s standard library.

```sh
python3 base/methods/svirskaya/sightline.py
```

The test leaves the position of the bell tower out of the fit. It compares a western view over the yard with a view rotated a quarter turn to see the other round window. Distances in this table are horizontal offsets from the church axis on a print scaled to 703 pixels in width. Right is positive.

| Frame | View | Church sides, px | Projected bell tower axis, px | Center bearing |
| --- | --- | --- | ---: | ---: |
| A1109 | West | −24 to +24 | +4 | 58° |
| A1109 | South | −24 to +24 | +103 | 329° |
| A1455 | West | −24 to +24 | +4 | 68° |
| A1455 | South | −24 to +24 | +102 | 338° |

The western view places the tower behind the main church, close to the axis of its drum. A second tower would lie well outside the church silhouette in the southern view. Trees or damage could also conceal it. The check supports the western approach and leaves the exact camera position open.

## Reproduce the map measurements

1. Find the church of St Michael on [S. A. Amelin’s plan, PDF page 338](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=338). The reference rectangle covers 30.5% to 48.9% of the page width and 38.1% to 54.8% of its height. At 987 pixels across this rectangle the church is at roughly (617, 427). The other controls are the two ends of the lane between the streets named Malaya and Bolshaya Kazarmennaya. The script reverses the pixel y coordinate for calculation.
2. Check the [church](https://www.openstreetmap.org/way/238935649), [detached tower](https://www.openstreetmap.org/way/98043459) and [cross street](https://www.openstreetmap.org/way/78411914). The map alignment leaves 12–23 m of error at the three controls. See [order 44, section V](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf) for the wartime street names. [L. I. Prokhorova, pp. 192–193](https://www.academia.edu/37725388/) describes an earlier route to the barracks near this church. That reference concerns 1917.
3. Test the group of buildings south of Malaya Kazarmennaya. The code favors points near the row of blocks, uses about 2.2 pixels per meter at the church and allows wide errors in the housing layout. The trial gable is at (427, 487). Two possible shorter roofs are at (369, 515) and (339, 527). These identifications are provisional. The model tests horizontal angles and does not model trees or hidden roof shapes.
4. Compare the rows printed by the script. Dropping one map control changes the camera estimates by about 65 m. Without the preference for the row of blocks the best solution for A1109 reaches the edge of the search area. Both records have a **250 m** uncertainty band. The few meters between their displayed pins are not a measured separation.

A dated aerial view of the yard or a clearly identified building in the foreground could narrow the positions. Neither the military unit nor the year of either photograph has been established from these details.
