# Finding the old photograph in a modern montage

[Album A, Из пепла и руин](https://ok.ru/smolenskgu/album/55717926273048) contains 69 montages. We found a candidate historical print for each. The 69 rows lead to **68 different entries** in the [atlas](../../atlas.csv), 46 on PastVu and 22 in other collections. A36 and A40 place the same tank and its cloud of dust in two different settings. The numbers here refer to album order at review time. Follow the individual links if the order changes.

| Register | How to use it |
|---|---|
| [montages.csv](montages.csv) | One row per A position. The print and comparison IDs refer to the unblended view. Find its date range and map point by `atlas_id`. Read `check` for the visual test. |
| [parallel.csv](parallel.csv) | The first 17 items from [album B](https://ok.ru/starysmole/album/55425187053593). Ten have a candidate in the atlas, including one more montage. Seven lack a date, a location or an eligible city photograph. B18–B50 each repeat a montage from A and have their own links in the first table. |
| [ties.csv](ties.csv) | Selected point correspondences on 69 historical layers and between 33 pairs of montages. Coordinates run from the upper left. Both views have width 469 pixels. Heights are recorded individually. |

No composite adds a photograph to the count. The link to the earlier print documents an alternative publication. We cannot usually establish which reproduction the artist actually used. The dated print can itself be a reproduction, and the atlas interval is sometimes a broad album date. [A65](https://pastvu.com/p/165535) shows work on the tram tracks in 1948. [A68](https://pastvu.com/p/246726) has conflicting evidence for 1943 and 1944. The album title cannot settle either date.

Use the [publications table](../../publications.csv) to locate other copies. For the [Aml compilation](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095), A0648 means position 648 in the survey. A10, A37 and A62 use wider prints of the views seen in our PastVu previews. Look up A0470, L058-4 and A1191 respectively in [overlap.csv](../../overlap.csv) for the corresponding source IDs. At 366 pixels across, the PastVu crops of these three prints have 905, 208 and 277 corresponding features respectively, including features outside the middle of the frame.

## What can fool the comparison

- [A16](https://ok.ru/smolenskgu/album/55717926273048/871176190488) and [this alternate composite](https://ok.ru/smolenskgu/album/917795443992/917843585048) use [the same group on a tank](https://ok.ru/smolenskgu/album/917795443992/917799402008). In [P255260](https://pastvu.com/p/255260) the poster and people differ.
- In [P301294](https://pastvu.com/p/301294) the street corner also seen in A22 looks convincing. The traffic favors [P301295](https://pastvu.com/p/301295). At A45 the leaning pole against the Press House makes a similar check possible. Compare A1382 with [P308562](https://pastvu.com/p/308562) and [P873350](https://pastvu.com/p/873350).
- The old detail covers very little of some images. A39 and A40 each have just six well-separated pairs retained after filtering. Check the bomb markings and the smoke respectively. Two other historical prints already had derivative reproductions in the catalog. We have marked O859829405209 and O849530289432 accordingly.
- The fitted patches all retain left to right orientation. The artist can move a person, a vehicle or the entire group relative to today's street. A surviving fragment cannot settle the layout of the missing portion. In particular we do not use the modern curb as a camera survey.

## Measurements

We screened 420 directed comparisons, including repeats, alternatives and nearby buildings. Existing reproductions were read in greyscale, resized with cubic interpolation to width 469 and integer height rounded down, then equalized with CLAHE (clip 1.8, 6 × 6 tiles). We used SIFT with contrast threshold 0.015, a nearest to second-nearest distance ratio below 0.84 and a projective fit with OpenCV USAC_MAGSAC at 3 pixels. `inliers` counts accepted matches. `area_fraction` is the area of their convex hull divided by the area of the montage. A high count on a facade alone can overstate the evidence.

In increasing distance ratio order retain up to 16 accepted pairs, at least 33 pixels apart in each view. [verify.py](verify.py) uses the 1,418 rounded pairs for a fresh least-squares fit for each row and checks all 119 album links against the registers. The largest median discrepancy is 1.55 pixels or less for A to historical print, 1.72 pixels or less for B to A. These are in-sample diagnostics for selected matches. No image files are required.

Run these checks at the repository root with NumPy and SciPy installed. The camera scripts use metres east and north from 54.79° N, 32.05° E and bearings clockwise from north. Position uncertainty includes the difficulty of identifying the landmarks.

```sh
python3 base/methods/ashes/verify.py
python3 base/methods/ashes/freight.py
python3 base/methods/ashes/sentry.py
python3 base/methods/ashes/hotel.py
```

## The freight yard

A3 uses the short print A1183 from the same exposure as A0727. Look at the narrow slots under the rim, arched window and horizontal molding of the round water tower in [Dorokhov's 1907 view](https://pastvu.com/p/175224) and in wartime print A0139. The [railway study](../railway-views/) distinguishes this tower at the Ryazan–Ural Railway freight station from the mill. See also [the northern yards](https://pastvu.com/p/347584), [station area](https://pastvu.com/p/1594445) and [railway approaches](https://pastvu.com/p/344997).

[freight.py](freight.py) adds 16 marks on the 552 × 571 print, including the footer, to the previous 62 on six views. From our former pin at (−138, 845) the tower would be about 58° **left** of the cathedral. In the print it is to the right. From (709, 896) it falls 8° right of the cathedral. We moved the pin about 850 m east, to a likely camera area looking 204°. The other view, A0139, shifts about 20 m to (725, 897) facing 205°. Both keep a 150 m search radius. The exercise cannot identify the precise track.

Suppress A0139 and the result for A0727 moves to (738, 900). Omit the old view instead and it moves to (697, 885). Increasing the tower diameter moves it to (724, 920). Two loose starts converge to low costs around 19. A third, from (420, 840), ends far from the yard at cost above 330. The solver is sensitive to its starting point. The order of the tower and cathedral is the simplest independent reason to discard the former pin.

## The sentries

Compare [A1](https://ok.ru/smolenskgu/album/55717926273048/871176242712) with [the unblended scene](https://ok.ru/starysmole/album/55583787778073/863581103385). On the 573 × 362 print, the rounded east end of the cathedral spans about x = 70–145. Three upper window heads are visible. The small domes nearly overlap and the belfry disappears. Compare the [nearby sector](https://pastvu.com/p/505325), [second view](https://pastvu.com/p/566446) and [third view](https://pastvu.com/p/1222039). Views from [the summer crossing](https://pastvu.com/p/604831) and [the far bank](https://pastvu.com/p/2061464) separate the domes and expose the belfry.

[sentry.py](sentry.py) gives a free fit near (663, 173), facing about 243°. Fixed focal length priors between one and two image widths allow (563, 98) through (797, 276). The western crossings at (−178, 146) and (101, 100) are on the wrong side of the apse. We chose a representative point on Soboleva Street near [the mouth of Krasny Ruchey](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/ulicy-goroda-smolenska/ulica-krasnyj-ruchej1/), facing 245° with a 350 m search radius. The wall and tower obstruct some possible lines of sight. The fit depends on an approximate alignment of partly hidden domes. The exact post and its relationship to any crossing are unresolved.

## The hotel

A30 and B28 show part of A0648, a newly cataloged exposure. The gun and track match. On the old print the projecting portico has paired pilasters and a side window, an urn on the ledge and two stacks of balconies beyond. Compare [Hotel Smolensk](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/zdanie-gostinicy-smolensk/) on Smirnov Square with [a September 1941 view](https://pastvu.com/p/1158103) and [a wider archive photograph](https://photo.rgakfd.ru/photo/1199936). See also [P359647](https://pastvu.com/p/359647) and [P293008](https://pastvu.com/p/293008). We retain the occupation interval, 1941–43.

[hotel.py](hotel.py) uses seven ledge marks on a 732 × 536 copy including its borders, with an approximate [building footprint](https://www.openstreetmap.org/way/239326029). Varying the wing, entrance depth, lens and retained corners moves the fit at (94, −1182) by up to 3.9 m with headings about 347°–352°. Allow 20 m for uncertain building dimensions, cropping and survey error.

## A nearby burial site

Two additional prints turned up while checking the tower by the sentry sector. A0420 shows seven graves at a pale, rounded base joining a straight wall at the right. A0421 shows the same junction and horizontal scars from another angle. A longer line of graves, helmets and a small tree are visible. [A reverse view](https://pastvu.com/p/845114) documents graves near [Kostyrevskaya Tower](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/bashnya-kostyrevskaya-krasnaya-kruglaya-porohovaya/). Compare [the street face](https://pastvu.com/p/479457), [another view](https://pastvu.com/p/2599323) and [the earlier profile](https://pastvu.com/p/2342408).

The curvature favors the river side. The cross outlines are consistent with the reverse view, but inscriptions are illegible and similar walls exist elsewhere. Neither row has been tied to named graves. Both points mark the proposed site at the base of [the tower](https://www.openstreetmap.org/way/98657961), with class C and no bearing. These prints are separate from the 68 entries above.
