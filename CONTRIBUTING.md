# Contribute one research result

A single new exposure, a confirmed duplicate, a corrected position, an original source or a reproducible negative result can all save other researchers time. Write your report and PR in English. Use the original language for names, source titles and archive identifiers as needed.

## 1. Claim a task

Read the [issues](https://github.com/watchmesink/smolensk-photo-history/issues), comments, [open pull requests](https://github.com/watchmesink/smolensk-photo-history/pulls) and [accepted reports](contributions/). Comment on one free issue, for example “Claiming СОМ 12862, entries 1–15. I’ll check the buildings on Universitetskaya Street.” Read the discussion again. The earliest active claim takes priority. If you stop, comment “Releasing” with the last record you checked. For a different collection, propose a separate issue with the range, location and period.

## 2. Verify each exposure

- Search the [seed catalog](base/photos.csv) by street, landmark, year and nearby coordinates. Check [other publications](base/publications.csv) and new reports. Search both [mapped PastVu records](https://pastvu.com/ps?f=r!380_geo!1_s!5_t!1_y!1826!1969) and [records without coordinates](https://pastvu.com/ps?f=r!380_geo!0_s!5_t!1_y!1826!1969).
- Locate the original catalog record or publication, its inventory number and page or panel. Distinguish the exposure date from printing and publication dates. The latest possible exposure year is 1969. The seed codes are I for individually dated views, S for dates based on series or context and U for ranges spanning multiple decades.
- Find the camera position within Smolensk using two independent landmarks or a physical constraint such as a small landing. Include approximate positions within a **20 m radius**. Test how far you could move the photographer before the landmarks stop lining up, especially along the line of sight. Keep a supported estimate of 15 or 20 m even when 10 m would overstate the precision. Give the bearing clockwise from true north. East is 90°, south 180° and west 270°. A cathedral across the river can help establish a bearing, but the point belongs on the photographer’s bank.
- Crops, retouched prints, mirrored versions and reprints share an exposure ID. A single postcard may show several exposures. Give each one a panel locator. Explain how each differs from its nearest match. Label caption-only comparisons. Never download images or attach them to GitHub.

### Search near a camera position

Run the following from the repository root with Python 3.10 or later. These commands search the seed, linked publications and new exposures in local reports without network access. Check the live PastVu site separately.

```sh
python3 tools/catalog.py "Городянк"
python3 tools/catalog.py W244798
python3 tools/catalog.py --near 54.788536 32.053498 10 --years 1941 1941
python3 tools/catalog.py --street Hauptstrasse
python3 tools/catalog.py --album 12862/8
python3 tools/catalog.py --export
```

Use `--max-radius 10` to select the narrower estimates. The default includes both bands up to 20 m. The filter also works with `--export`. The `--near` arguments are latitude, longitude and a separate search distance in meters. The years filter includes overlapping intervals. In the initial survey, the staircase query finds 14 candidates by time and place. Several shots can come from the same spot.

Use `--street` alone to search [order 44, dated 13 December 1941](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf). Try `Hauptstrasse`, `Хауптштрассе` or `Sovetskaya ulitsa`. This is a separate lookup of the names as recorded at the time. The order can help interpret a sign or caption. A name match alone cannot locate a photograph. See [the transcription notes](base/README.md#street-names-in-1941) for limitations.

Use `--album` alone to compare the two [construction albums of 1929–1935](base/README.md#construction-albums-of-19291935) by code or English subject. A topic can have several records even when the images differ.

The last command builds `dist/catalog.csv` and `dist/cameras.geojson` for local use, including QGIS. GeoJSON stores longitude first. The seed and export include `radius_band_m` for each camera. Values of 10 and 20 mark the upper end of each estimate band. Seed entries have no finer `radius_m` value. Give an estimate for each new submission. Describe what constrains it and which assumptions affect it. The maintainer reviews corrections in `findings` separately. Export leaves existing records untouched.

## 3. Prepare one report

Copy [the report example](examples/report.json) or [the photo example](examples/photo.json) to `contributions/<issue-number>.json`, such as `contributions/4.json`. Replace all sample data. The example photo is already in the seed, so resubmitting it should fail.

| Field | What to provide |
|---|---|
| issue, owner, scope | Issue number as an integer, GitHub username without @ and exact range checked |
| checked | For each source, a stable public `url` and a specific `result` |
| findings | Conclusion, catalog IDs, duplicates with links, limits and remaining questions |
| photos | Only new, verified exposures. Use `[]` for corrections and negative results |
| id, title, url, locator | An ID such as `s4-01`, caption, public record and inventory number, page or panel |
| year_from, year_to, dating | Earliest and latest possible years and the reasoning behind them. Repeat a single year twice |
| place, lat, lon, azimuth | Camera location, WGS 84 latitude and longitude and bearing in degrees, 0 ≤ α < 360 |
| location_class, radius_m, interior | A for a tight physical constraint or B for reconstruction. Estimate a radius greater than zero and at most 20 m. Use `true` for interiors |
| evidence, controls, comparison | How you verified the position, at least two distinct reference links and the closest comparison with a reason the exposure differs |

If the date might fall after 1969, the camera cannot be placed within 20 m, the direction is unknown or a possible duplicate remains unresolved, keep that candidate in `findings` and `checked` for follow-up. To challenge a position, cite its ID, link the evidence and describe a test. Keep the seed CSVs and other reports unchanged.

## 4. Submit a pull request

In the browser, [fork the project](https://github.com/watchmesink/smolensk-photo-history/fork), make a new branch and add the JSON file. Use **Compare & pull request** to target `watchmesink/smolensk-photo-history:main`.

For the CLI, start from a fresh clone of the upstream repository. The example uses issue 4. Replace it with your number. Skip `gh repo fork` if you already have a fork.

```sh
n=4
repo=watchmesink/smolensk-photo-history
me=$(gh api user --jq .login)
gh repo fork "$repo" --clone=false
git switch -c "research/$n"
cp examples/report.json "contributions/$n.json"
```

Fill in your report, then run the checks and review the diff before pushing.

```sh
python3 tools/check.py
git add "contributions/$n.json"
git diff --cached
git commit -m "Research findings for #$n"
git push "https://github.com/$me/smolensk-photo-history.git" "HEAD:refs/heads/research/$n"
gh pr create --repo "$repo" --base main --head "$me:research/$n" --template pull_request_template.md
```

For a noninteractive agent, fill in the [PR template](.github/pull_request_template.md) outside the checkout and replace `--template pull_request_template.md` with `--title "Short finding for #$n" --body-file PATH_TO_BODY`. Check for an existing PR before retrying. Update the same branch if a PR exists.

Use `Closes #4` for a completed issue or `Refs #4` for partial work, with your actual issue number. The offline checks verify structure and geographic limits. A reviewer evaluates the geometry and duplicate comparisons. Leave merging to the maintainer.

