# Finding a Smolensk photograph by its archive number

Search [rgakfd-index.csv](../../rgakfd-index.csv) for the Cyrillic inventory number, subject or year. The link opens the original description at the Russian State Film and Photo Archive (RGAKFD). A `record_ids` value points to [a catalog record](../../photos.csv) or [a PastVu card](../../pastvu.csv) with the prefix P. A blank leaves a research question open.

## Coverage of the first inventory

We checked 457 distinct descriptions from [the city index](https://photo.rgakfd.ru/object/41524), keyword results and album listings. The archive associated 421 with the city. We left out 128 dated after 1979. Of the 293 retained cards, 285 have readable year ranges. Five cards have album and item numbers in place of shelf marks. This is a snapshot of the descriptions we could access. There can be gaps even within [a single album](../station/album261.md#listing-coverage).

| Status | Cards in the first pass | How to use them |
|---|---:|---|
| `catalog` | 148 | 152 mapped photographs. Four cards each contain two different views. |
| `pastvu` | 19 | 18 matched PastVu records. One originally lacked a pin. |
| `review` | 14 | Candidate sites based on the captions and period addresses. Check the exposure, date and possible copies before adding one. |
| `unplaced` | 112 | The information reviewed so far could not support a specific site. |

The initial map join linked 166 archive cards to 169 distinct records. For example, [0-153083](https://photo.rgakfd.ru/photo/256862) and [0-262786](https://photo.rgakfd.ru/photo/260398) both correspond to [P246689](https://pastvu.com/p/246689). The photographs of the destroyed station [а](https://photo.rgakfd.ru/photo/252968) and [б](https://photo.rgakfd.ru/photo/252976) match [one view](https://pastvu.com/p/1206518) and [the other](https://pastvu.com/p/1206517) separately. [The composite](https://pastvu.com/p/1201012) is a poor choice of link for either. [P760135](https://pastvu.com/p/760135) has a particularly tight preview crop. The part under the projecting clock and the upper facade opposite agree with the [wider print](https://photo.rgakfd.ru/photo/256840). The association remains provisional. The [burning building](https://photo.rgakfd.ru/photo/256710) repeats [P1926618](https://pastvu.com/p/1926618) but does not supply a street.

A subsequent [cinema entrance comparison](../cinema/) moved 0-252371 from `unplaced` to `catalog` with a tentative scene pin. The [November sequence](../liberation/two-joins.md) added 0-257016-б. The index now has 150 catalog cards with 154 mapped photographs, 19 matches to PastVu, 14 candidates and 110 unplaced records. One of the 19 still has no site. The mapped join links 168 archive cards to 171 records.

The field `author_original` preserves the archive's **Авторы съемки** heading as written. The URL points to the corresponding archive authority record. In this snapshot 90 cards give a name and 203 leave it blank. There are 15 distinct headings. Several may refer to a single photographer. Compare the [source credits and acquisition notes](../liberation/survey.md) before joining initials or transferring names between copies.

We preserve the original date text, including `05.943` and `октябрь 12943`. Five more descriptions omit dates. The mapped record can have a narrower or corrected date based on another publication. See [the two imperial visits](../imperial-visit/) for an example.

## What counts as a place

- **[В-664, Kalinin speaking in 1919](https://photo.rgakfd.ru/photo/54330).** An [account of the visit on 9 June](https://itexts.net/avtor-avtorov-kollektiv/113234-smolensk-avtorov-kollektiv/read/page-2.html) distinguishes an outdoor meeting at the Narva barracks parade ground from an evening event in the Palace of Labour. Trees, the rostrum and the three windows behind it support the outdoor event. Neither the day nor the particular building can be read from the photograph. We use a tentative site on [Narvskaya](https://pastvu.com/p/1763079) and retain the archive year.
- **[0-29035, a bond check in 1936](https://photo.rgakfd.ru/photo/936032).** The caption gives the venue of the check. The [plant history](https://kdmsmolensk.ru/history/) dates the Kalinin name to 1932. We use the [factory grounds](../construction/) south of Vitebskoye Highway. The window gives no secure room or direction.
- **[0-29267, railway management](https://photo.rgakfd.ru/photo/968418)** and [the agricultural institute graduates](https://photo.rgakfd.ru/photo/861972) illustrate the risk of placing people at an employer's or school's address. Neither caption gives a venue. The [exam](https://photo.rgakfd.ru/photo/1033996), by contrast, merits checking at [the institute's former site](https://sciencelab.sgsha.ru/about/). We keep it in the separate review layer.

Compare [the episcopal monuments in May 1943](tombs.md), [wartime schools and public buildings](../institutions/), [medical institutions](../institutions/medical.md) and [the May market sequence](../market/). The archive's place field is a useful filter. It cannot resolve a suburb or a village by itself.

## Reproduce the counts

Run `python3 tools/atlas.py` from the repository root. This produces `dist/rgakfd-review.geojson` with tentative subjects only. The main GeoJSON excludes them. Query `dist/smolensk.sqlite` as follows.

```sql
SELECT status, count(*) FROM rgakfd_index GROUP BY status;

SELECT count(DISTINCT archive_id) AS source_cards,
       count(DISTINCT record_id) AS records,
       count(DISTINCT group_id) AS map_points
FROM rgakfd_mapped;

SELECT inventory, date_text, record_id, lat, lon, pin_type, azimuth, archive_url
FROM rgakfd_mapped WHERE inventory LIKE 'П-29%' ORDER BY inventory;

SELECT inventory, date_text, record_id, author_original, author_url
FROM rgakfd_mapped WHERE author_original LIKE 'Великжанин%'
ORDER BY author_url, inventory;

SELECT archive_id, caption, url
FROM rgakfd_index WHERE status = 'unplaced' AND year_from <= 1945;
```

`rgakfd_links` retains matches without map positions. `rgakfd_mapped` joins each match to its own record. Use `group_id` for the display point. Original descriptions belong to the [archive](https://photo.rgakfd.ru/). Location checks refer to [PastVu](https://pastvu.com/) and [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).
