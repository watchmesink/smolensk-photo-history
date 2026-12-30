# Postwar trams through the 1960s

[84 listings](cards.csv) · [75 comparisons](matches.csv) · [Earlier views](../early/) · [1970s and Amelin family photographs](../seventies/comparisons.md)

The [TransPhoto album](https://transphoto.org/articles/9196/) mixes original photographs, printed editions, later reproductions and film. This subset covers listings with a first displayed year from 1944 through 1969. A first displayed year may be part of a range or a one-sided estimate.

| Outcome | Listings | How to use the result |
| --- | ---: | --- |
| PastVu | 71 | 71 distinct PastVu records in 70 groups. One is a composite. Check the relationship before counting. |
| Additional catalog | 7 | Four earlier placements plus three from this pass. |
| Unplaced | 5 | No coordinates transferred from the vehicle, collection or display location. |
| Film | 1 | Excluded from the photography count. |

The two data files follow the [early album measurement method](../early/#recheck-the-evidence). The source pins and directions come from the individual TransPhoto cards. The atlas ID points to the current catalog group. Dates, street names and vehicle links retain the claims of the source. An empty field indicates missing evidence. The [album section for the 1970s](../seventies/) is a separate set of 54 listings.

## Three placements

* [1846080](https://transphoto.org/photo/1846080/), Hotel Smolensk. Compare the [second publication](https://ok.ru/smolenskgu/album/55094327705624/851481084440), the [entire facade](https://pastvu.com/p/1664315) and the [entrance from the square](https://pastvu.com/p/402103). The camera faces roughly north along the east face. Matching the two roof heights, balcony rows and next block places it near the square, about 50 m south of the supplied position. The [linked car](https://transphoto.org/vehicle/360159/#n420224) was in service from 1952 to June 1975. The interval spans three decades.
* [1846398](https://transphoto.org/photo/1846398/), Nikolsky Gate. The yellow and red tram passes a truck, unlike [862359](https://pastvu.com/p/862359) or [167906](https://pastvu.com/p/167906). The externally visible old entrance, the short wall with the tram arch and the top of the tower put the camera on the eastern approach looking west-northwest. Dropping the near tower corner from the estimate moves it by about 30 m. The date range uses the source’s 1968 lower bound, based on the identification of [11 Tukhachevskogo](https://www.openstreetmap.org/way/239325930), and withdrawal of [car 21](https://transphoto.org/vehicle/242520/#n266706) in 1972. Check the building through this particular opening before transferring that date to other views.
* [1917116](https://transphoto.org/photo/1917116/), 1961. A **tentative scene location** at the [Roslavl loop](https://www.openstreetmap.org/node/1151936896) follows an explicitly tentative identification. The car is standing beside open ground. [Another record](https://transphoto.org/photo/1358766/) places car 27 on route 5 further along the line in 1967. This supports the corridor only. No camera or direction is inferred.

## What changes a comparison

**One gate and two moments.** The [near car](https://transphoto.org/photo/1846401/) agrees with [167906](https://pastvu.com/p/167906). The traffic, gate and white cloud are aligned. Their pins differ by 292 m. The TransPhoto position would put the photographer inside the wall. The layout fits the eastern approach on PastVu. A second [Turist postcard](https://transphoto.org/photo/406580/) shares 170 inliers with the first PastVu copy. The cars in the opening and the clouds have changed. The new postcard credits [331392](https://pastvu.com/p/331392), whose upper crop shares the clouds, foliage and wall detail. The changed traffic and clouds distinguish the two exposures.

**A panorama.** [2239484](https://transphoto.org/photo/2239484/) credits [707028](https://pastvu.com/p/707028), which joins [165512](https://pastvu.com/p/165512) at left to [165511](https://pastvu.com/p/165511) at right. The component links are recorded as `panel`, and the credited panorama as `composite`. They remain three separate source records. Only `same` and `composite` rows identify reviewed publications of the whole subject. The remaining `different` row records the test that failed at the gate.

**A crop.** [The fishermen](https://transphoto.org/photo/1979233/) are missing from the upper preview on [2549911](https://pastvu.com/p/2549911). The skyline and spire agree in the small common area. The descriptions specify the same event, and both lead back to the regional archive. At [the bridge](https://pastvu.com/p/424410), [1853723](https://transphoto.org/photo/1853723/) and [858009](https://transphoto.org/photo/858009/) are two listings of a single view.

**A conflicting location.** [925431](https://transphoto.org/photo/925431/) is credited to P. Sychikov in *Rabochy Put*, 16 November 1947. The listing gives Roslavl Highway and a tentative 7 November capture date. [The operator’s history](https://muttp.ru/o-predpriyatii/istoriya-predpriyatiya/) names a different route on 6 November. [The linked car](https://transphoto.org/vehicle/368011/#n435703) shows a January 1948 transfer. The route, date and car identification need independent checks against a legible newspaper page. The other four unplaced records show vehicles, a delivery or staff, with insufficient evidence to locate the scene.

The registry can be checked without media files. Run `python3 tools/test_project.py TestCatalog.test_postwar_tram`.
