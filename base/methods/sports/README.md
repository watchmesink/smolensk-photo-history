# Which stadium is in the photograph?

The [college gallery](https://sgus.ru/universitet/muzey/tekhnikum-fizicheskoy-kultury-1930-1950/) mixes local events with trips. The [institute gallery](https://sgus.ru/universitet/muzey/institut-nachalo-deyatelnosti/) also includes practical work in schools. These identifiers refer to illustrations within the respective sections. The university used some images twice with different dates.

## A western view across the college ground

SP003, file `002_2.jpg`, shows D. A. Kuznetsov and students at a city athletics meet. The caption begins with 1949 and ends with 1947. The range in the catalog retains both readings. The following illustration places a different team in Tula.

The best comparison is [the wartime cemetery view](https://pastvu.com/p/364013). At left, five narrow openings in the raised storey stand above a much longer residential facade. At right are the wide, regularly divided windows of the [Western Railway offices](https://pastvu.com/p/720439). In SP003 the return wall at right hides the gap between the two buildings. The [aircraft on the field](https://pastvu.com/p/687927) and [the frontal office view](https://pastvu.com/p/367204) help separate that office from the [teaching building](https://pastvu.com/p/2666811). The university [describes the adjacent stadium on printed page 14](https://sgus.ru/o-nashem-yubilee/SGUS95.pdf#page=15).

Run `python3 base/methods/sports/skyline.py` from the root. The four horizontal coordinates on a 960-wide reproduction are 87, 240, 609 and 840. The last is a window centre. The model approximates the two facades with the current footprints at [24 Gagarina](https://www.openstreetmap.org/way/99904579) and [22 Gagarina](https://www.openstreetmap.org/way/1418561773). The spacing of the office windows and changes to the residential block dominate the uncertainty.

| Assumed office bay | Western trial, east/north metres | Bearing | Western residual | Eastern trial residual |
| --- | --- | --- | --- | --- |
| 4.1 m | −119, −2536 | 284° | 4.1 px | 6.0 px |
| 4.7 m | −140, −2554 | 292° | 0.0 px | 8.0 px |
| 5.1 m | −152, −2561 | 297° | 2.4 px | 12.9 px |

Each eastern optimum lies at the west edge of that trial and requires a much longer lens. The western field is more plausible. Four marks fitted to four camera parameters cannot supply an independent error bound. The map uses an approximate 294° direction with an 80 m search radius. A longer lens or a different original crop could put the camera farther east.

SP016, file `005_2.jpg`, is the first postwar physical culture parade in Smolensk according to the museum. Its long window rows are partly hidden by flags. The raised section on the distant left is too narrow to transfer the SP003 marks reliably. Keep the 1945 parade open. In SP040 the sign reads ИРБИТ. The city name in the 1920 caption deserves a second source before mapping it.

## Other grounds

- The BVO stadium occupied the former parade ground in Lopatinsky Garden. Compare [the wooden stands](https://web.archive.org/web/20260114081839/https://old-smolensk.ru/?p=4817) and [the pole vault](https://pastvu.com/p/402569). [PastVu 352571](https://pastvu.com/p/352571) cites [СОМ 12863/81](https://goskatalog.ru/portal/#/collections?id=6609557). The other construction album's [СОМ 12862/62](https://goskatalog.ru/portal/#/collections?id=6609468) has the same subject. See the [album concordance](../../construction-index.csv).
- The [postwar stadium project](https://www.rabochy-put.ru/society/144460-kak-stroili-stadion-spartak-v-smolenske.html) occupied a different site. Compare the [construction](https://pastvu.com/p/480440) and [entrance](https://pastvu.com/p/941693). The Smolensk Museum Reserve names Spartak in the records of [Mark Bernes performing in 1963](https://goskatalog.ru/portal/#/collections?id=10258179) and [the 1969 veterans’ football match](https://goskatalog.ru/portal/#/collections?id=9070830). The [second festival record](https://goskatalog.ru/portal/#/collections?id=9070533) gives no performer or venue.
- SP031, file `010.jpg`, depicts morning exercises at the prewar rest home in Krasny Bor in 1930. The museum names G. V. Starov at left. The [record for СОМ 21089/6](https://goskatalog.ru/portal/#/collections?id=11218030) gives the same activity, place and year. The 2021 [State Catalog extract](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e) lists Старов Г.В. in `obtainingSource` for all 19 items. This supports a common provenance. The two references count once pending an exact print comparison.
- SP001, file `001.jpg`, shows N. A. Nikonov by a flag at a competition in 1949. The full caption locates it in Krasny Bor. The [city guide](https://itexts.net/avtor-avtorov-kollektiv/113234-smolensk-avtorov-kollektiv/read/page-10.html) describes the recreation area. The [trade union history](https://smolprof.ru/2013/03/19/lr-2013-3/) dates the later resort to the early 1960s. The woodland markers for these two photographs and [PastVu 974190](https://pastvu.com/p/974190) and [1343853](https://pastvu.com/p/1343853) are approximate to kilometres. A shared point conveys no claim of a common building.

## Check the records

Use `python3 tools/catalog.py --series 21089` for Starov’s 19 records. The 1927 Education Day titles and descriptions shift between a star formation, a procession on Pushkina, a meeting and a dance. Item 9 explicitly says 1927 despite the late date field. Do not equate any two of these prints by event alone.

For the other camps, search [the museum index](../../museum-index.csv) by series. СМЗ КП 22932/1–3 names Gorky camp in 1940–41. СМЗ КП 36644/2–10 covers workers’ children in 1948. СМЗ КП 36792 places a 1949 camp at Khokhlovo school, a 1954 camp at school no. 3 in Dubrovyonka and a 1955 camp in Krasny Bor. Its [1980 gate](https://goskatalog.ru/portal/#/collections?id=9071410) and [dormitory](https://goskatalog.ru/portal/#/collections?id=9071036) are comparison records outside the period. [Issue 65](https://github.com/watchmesink/smolensk-photo-history/issues/65) tracks locations within the woods and possible duplicate prints.
