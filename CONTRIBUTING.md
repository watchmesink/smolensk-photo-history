# Contribute one research result

A single new exposure, a confirmed duplicate, a corrected position, an original source or a reproducible negative result can all save other researchers time. Write your report and PR in English. Use the original language for names, source titles and archive identifiers as needed.

## 1. Claim a task

Read the [issues](https://github.com/watchmesink/smolensk-photo-history/issues), comments, [open pull requests](https://github.com/watchmesink/smolensk-photo-history/pulls) and [accepted reports](contributions/). Each issue covers a source or a research problem. Choose a free batch or a question that fits into about 30 minutes. Comment on that issue, for example “Claiming СОМ 12862, entries 1–15. I’ll check the buildings on Universitetskaya Street.” Read the discussion again. The earliest active claim to a specific range takes priority. Other contributors can work on disjoint ranges. If you stop, comment “Releasing” with the last record you checked. For a different collection, propose a separate issue with the range, location and period.

## 2. Verify each exposure

- Search the [seed catalog](base/photos.csv) by street, landmark, year and nearby coordinates. Check [other publications](base/publications.csv) and new reports. Search both [mapped PastVu records](https://pastvu.com/ps?f=r!380_geo!1_s!5_t!1_y!1826!1979) and [records without coordinates](https://pastvu.com/ps?f=r!380_geo!0_s!5_t!1_y!1826!1979).
- Locate the original catalog record or publication, its inventory number and page or panel. Distinguish the exposure date from printing and publication dates. The latest possible exposure year is 1979. The seed codes are I for individually dated views, S for dates based on series or context and U for ranges spanning multiple decades.
- Identify a specific place in Smolensk. If you can estimate the camera position, place a camera pin. The bearing is measured clockwise from true north. East is 90°, south 180° and west 270°. Keep approximate estimates at any defensible scale. If you can identify a building, square or specific street segment but the camera remains unknown, place a scene pin. A city name alone is insufficient. Explain how you ruled out another site.
- Crops, retouched prints, mirrored versions and reprints share an exposure ID. A single postcard may show several exposures. Give each one a panel locator. Explain how each differs from its nearest match. Label caption-only comparisons. Never download images or attach them to GitHub.

### Search near a camera position

Run the following from the repository root with Python 3.10 or later. The default search includes every mapped PastVu card dated through 1979, the seed, linked publications and new exposures in local reports. Use `--pending` to search unplaced and late-range cards. Check the live PastVu site for updates.

```sh
python3 tools/catalog.py "Городянк"
python3 tools/catalog.py W244798
python3 tools/catalog.py --near 54.788536 32.053498 10 --years 1941 1941
python3 tools/catalog.py --street Hauptstrasse
python3 tools/catalog.py --album 12862/8
python3 tools/catalog.py --series 5661/173-192
python3 tools/catalog.py --book 'occupation cathedral'
python3 tools/catalog.py --overlap P1148142
python3 tools/catalog.py --source pastvu P759038
python3 tools/catalog.py --source additional --count
python3 tools/catalog.py --pending --count
python3 tools/catalog.py --export
```

Use `--period postwar` for photographs dated entirely within 1946–1979. The alternatives are `prewar`, `wartime` and `mixed`. Use `--pin scene` for known subjects, `--pin camera` for estimated viewpoints or `--directed` for positions with bearings. The default includes all. `--max-radius 50` is an optional filter for camera estimates with a known radius. `--count` counts matches. `--export` writes just the selected records and replaces the previous local export. The `--near` arguments are latitude, longitude and a separate search distance in meters. The years filter includes overlapping intervals. The staircase query finds candidates by time and place across both collections. Several shots can come from the same spot.

Use `--street` alone to search [order 44, dated 13 December 1941](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf). Try `Hauptstrasse`, `Хауптштрассе` or `Sovetskaya ulitsa`. This is a separate lookup of the names as recorded at the time. The order can help interpret a sign or caption. A name match alone cannot locate a photograph. See [the transcription notes](base/README.md#street-names-in-1941) for limitations.

Check `--overlap` with the public source URL or a PastVu ID. Try `--book Amelin` for [book credits and links to check](base/README.md#books-and-possible-reprints). These lookups support `--count`. A match is a lead to investigate. Check the publication or panel number and explain how you established the relationship.

Use `--series` to pull the inventory items in your claim and compare known publications. For example, `python3 tools/catalog.py --series 30089/114-132` shows one of two parallel 1973 sets. The [museum series](base/README.md#museum-series) are separate from accepted exposures.

Use `--album` alone to compare the two [construction albums of 1929–1935](base/README.md#construction-albums-of-19291935) by code or English subject. A topic can have several records even when the images differ.

For [a combined SQLite database and a grouped map](base/README.md#combined-map), run `python3 tools/atlas.py`. The search command with `--export` builds `dist/catalog.csv` and `dist/cameras.geojson` for local use, including QGIS. GeoJSON stores longitude first. The optional `radius_band_m` is a rough upper estimate. Only give `radius_m` in a submission if you can explain it. Neither field is a measured error. The maintainer reviews corrections in `findings` separately. Export leaves existing records untouched.

## 3. Prepare one report

Copy [the report example](examples/report.json) or [the photo example](examples/photo.json) to `contributions/<issue-number>-<batch>.json`, such as `contributions/4-sheets-01-15.json`. Replace all sample data. The example photo is already in the seed, so resubmitting it should fail.

| Field | What to provide |
|---|---|
| issue, owner, scope | Issue number as an integer, GitHub username without @ and exact range checked |
| checked | For each source, a stable public `url` and a specific `result` |
| findings | Conclusion, catalog IDs, duplicates with links, limits and remaining questions |
| photos | Only new, verified exposures. Use `[]` for corrections and negative results |
| id, title, url, locator | A unique ID such as `s4-sheets-01-15-01`, caption, public record and inventory number, page or panel |
| year_from, year_to, dating | Earliest and latest possible years and the reasoning behind them. Repeat a single year twice |
| place, lat, lon, azimuth | A specific place, latitude and longitude in WGS 84, and a camera bearing from 0 to less than 360 degrees or `null` |
| aerial | Optional boolean. Use `true` for a photograph taken from an aircraft. Set `interior` to `false`. A view from a roof, tower or hill is a ground view |
| location_class, radius_m, interior | A for a physically constrained camera, B for an estimated camera, C for a scene. A positive camera radius in meters or `null`. Use `true` for interiors |
| evidence, controls, comparison | What the point represents, the clues you used, one or more independent source or map links and your closest comparison. Explain why the exposure is distinct |

For C set **both** `azimuth` and `radius_m` to `null`. For A and B fill either camera field only where supported. If the date might fall after 1979, the location is not identifiable or a likely duplicate remains unresolved, keep the reference in `findings` and `checked`. To challenge a position, cite its ID, link the evidence and describe a test. Keep the seed CSVs and other reports unchanged.

## 4. Submit a pull request

In the browser, [fork the project](https://github.com/watchmesink/smolensk-photo-history/fork), make a new branch and add the JSON file. Use **Compare & pull request** to target `watchmesink/smolensk-photo-history:main`.

For the CLI, start from a fresh clone of the upstream repository. The example uses issue 4. Replace it with your number. Skip `gh repo fork` if you already have a fork.

```sh
n=4
batch=sheets-01-15
repo=watchmesink/smolensk-photo-history
me=$(gh api user --jq .login)
gh repo fork "$repo" --clone=false
git switch -c "research/$n-$batch"
cp examples/report.json "contributions/$n-$batch.json"
```

Fill in your report, then run the checks and review the diff before pushing.

```sh
python3 tools/check.py
git add "contributions/$n-$batch.json"
git diff --cached
git commit -m "Research findings for #$n"
git push "https://github.com/$me/smolensk-photo-history.git" "HEAD:refs/heads/research/$n-$batch"
gh pr create --repo "$repo" --base main --head "$me:research/$n-$batch" --template pull_request_template.md
```

For a noninteractive agent, fill in the [PR template](.github/pull_request_template.md) outside the checkout and replace `--template pull_request_template.md` with `--title "Short finding for #$n" --body-file PATH_TO_BODY`. Check for an existing PR before retrying. Update the same branch if a PR exists.

Use `Refs #4` with the actual issue number. Leave the issue open for further batches. Give the next unchecked range in the PR and issue comment. The offline checks verify structure and geographic limits. A reviewer evaluates the geometry and duplicate comparisons. Leave merging to the maintainer.
