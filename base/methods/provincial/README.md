# Two volumes of Provincial Smolensk

The Smolensk Museum Reserve describes the [city centre inside the walls](https://www.smolensk-museum.ru/kiosk/cd-izdaniya/gubernskiy_gorod_smolensk_chast_i_centralnaya_chast_goroda/) and the [outlying settlements](https://www.smolensk-museum.ru/kiosk/cd-izdaniya/gubernskiy_gorod_smolensk_chast_ii_gorodskie_predmestya_slobodi/) separately. Both collections cover a much wider period than this project. The public albums identify the publication as «Губернский город Смоленск», Smolensk, 2008. Some PastVu credits give 2009. The publication year cannot date a photograph.

[Browse 222 panels](panels.csv) · [Volume I](https://ok.ru/smolenskgu/album/55203905667096) · [Volume II](https://ok.ru/smolenskgu/album/55108715806744)

| Volume | Illustrated sheets | PastVu candidates | Further comparisons | In the catalog | Drawings | Unresolved | Panels |
|---|---:|---:|---:|---:|---:|---:|---:|
| I | 61 | 84 | 7 | 11 | 2 | 8 | 112 |
| II | 59 | 92 | 3 | 8 | 1 | 6 | 110 |
| Total | 120 | 176 | 10 | 19 | 3 | 14 | 222 |

This is a review of the public copies. Of 146 album entries, 23 covers, chapter headings, plans, introductory or end sheets were set aside. Three more were unavailable for comparison. Their links are [I, position 41](https://ok.ru/smolenskgu/album/55203905667096/902043382808), [I, 44](https://ok.ru/smolenskgu/album/55203905667096/902043382040) and [II, 63](https://ok.ru/smolenskgu/album/55108715806744/902126561304). Other parts of some sheets fall below the visible edge. Check a full copy if you have access.

## How to read the index

* `sheet_url` locates the publication. `album_position` records the order when surveyed. It can change. `panel` is the part examined, counting from the top. Printed image numbers, page numbers and album positions differ. For example, [I, 40](https://ok.ru/smolenskgu/album/55203905667096/902043383064) shows a demolition above a second, partly visible view. The printed date below the bulldozer applies to the upper view.
* `pastvu_candidate` gives one direct comparison with strong visual agreement. `pastvu_review` marks ten weaker comparisons that deserve another look. Both can include partial views, retouching or a crop within a wider panorama. These are leads for checking duplicates. None of the 186 comparisons adds to the catalog total. They include [one unplaced record](https://pastvu.com/p/1653583) and [one dated 1982–83](https://pastvu.com/p/1471820).
* `catalog` links to an existing [photo ID](../../photos.csv). Search [publications.csv](../../publications.csv) by `part_id` for alternative sources. The 19 rows are already counted. For example, [II, 38, lower panel](https://ok.ru/smolenskgu/album/55108715806744/902126466840) and [this photograph of the 1929 fire in Rachyovka](https://ok.ru/smolenskgu/album/55144877391896/851454008600) refer to one exposure.
* `title_for_lookup` comes from the proposed PastVu comparison or the catalog. Treat it as a search aid. `drawing` and `unresolved` rows have no photograph count. One panel can contain more than one view. See [the double postcard](https://ok.ru/smolenskgu/album/55203905667096/902043507224) in I, 62.

## How many copies does a credit find?

Filter [book-index.csv](../../book-index.csv) for `book=provincial`. **53 PastVu records** name the work. Of the 186 proposed comparisons, 49 point to one of these records and **137 point to other records**. This difference is why checking the source field alone can overstate how many photographs are new. The comparisons may point to a different edition, a related view or another print from the same negative. They do not prove which publication a contributor used.

The four credits without a direct index entry are the [Metiz works](https://pastvu.com/p/299307), the [savings bank](https://pastvu.com/p/411685) and two views of Vitebsk Highway, [with road work](https://pastvu.com/p/411692) and [with a bus](https://pastvu.com/p/411323). The [wider savings bank view](https://ok.ru/smolenskgu/album/55203905667096/902043381016) has a car and a different angle on the side facade. Compare it with the closer view before merging anything.

To reproduce the credit check from the repository root, run

```sh
python3 - <<'PY'
import csv
from pathlib import Path
base = Path('base')
def rows(name):
    with (base / name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))
panels = rows('methods/provincial/panels.csv')
credits = {r['pastvu'] for r in rows('book-index.csv') if r['book'] == 'provincial'}
links = {r['pastvu'] for r in panels if r['pastvu']}
print(len(panels), len(credits), len(links & credits), len(links - credits))
print(sorted(credits - links))
PY
```
