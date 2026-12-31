# A western approach to Cathedral Hill in 1941–43

Two additional frames in [Aml's occupation album](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) show different parts of the road west of the hill. The source supports an occupation interval for both. The photographs have no secure day or month.

* **A0768** has a chimney stump in front of the surviving three-storey building, two high windows next to the end of its wall and a low row of sheds across the gap. [308174](https://pastvu.com/p/308174) shows the same end wall, stump and shed line at larger scale. The foreground and overlap differ. [432663](https://pastvu.com/p/432663) has traffic and snow, with the tall block left of the cathedral. Use the junction area near the east end of [old Studencheskaya](https://www.openstreetmap.org/way/110343246), with a 100 m allowance.
* **A1040** looks down a much longer stretch of wet, rutted road. A surviving low wall runs along the right. [630995](https://pastvu.com/p/630995) shows a winter approach to the same skyline with a much more open right slope. Check the right edge of the cathedral against [168020](https://pastvu.com/p/168020). The road corridor is identifiable. Several points along it are plausible, so allow 250 m.

The [wartime map reproduced in Menshagin's memoirs](https://imwerden.de/pdf/menshagin_vospominaniya_pisma_dokumenty_2019__ocr.pdf#page=338) separates the road west of the old Reznitskaya ravine from the riverside route. The urban blocks have changed. The two labels are positions for viewing the scene, without assigning house numbers.

## A check that does not require the image files

Run `python3 base/methods/studencheskaya/check.py` from the repository root. Coordinates are measured across copies 600 pixels wide. D, H and F are the outer, high and opposite dome crosses. A and C are the two limits of the visible cornice. G is the cathedral belfry and U is the smaller dome to the south. The model approximates both buildings using [the cathedral](https://www.openstreetmap.org/way/114517932), [its belfry](https://www.openstreetmap.org/way/98240595) and [the Epiphany Cathedral](https://www.openstreetmap.org/relation/7128678).

At each trial station fit focal length and horizontal centring. Omitting G and U from the fit still reproduces both to within 3 pixels on the two new views. The two older controls are included for comparison. The bell on 308174 misses by about 12 pixels with that control omitted. Do not treat the PastVu pin as ground truth.

For A1040 moving 150 m east or west changes the horizontal RMS error by at most 0.1 pixel as the lens parameter adjusts. A0768 also admits a good skyline fit farther west. The distance in that case depends on the foreground building. The small residuals support the skyline alignment and cannot determine the camera range by themselves.
