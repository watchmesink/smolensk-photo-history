# Smolensk in historical photographs

Help map **where photographers stood and which way they looked** in Smolensk before 1970. Our first priority is finding prewar and World War II photographs missing from [PastVu](https://pastvu.com/). We keep links and metadata only.

**[Pick an issue](https://github.com/watchmesink/smolensk-photo-history/issues) · [Browse 560 photographs](base/photos.csv) · [Explore sources](SOURCES.md) · [See work in progress](https://github.com/watchmesink/smolensk-photo-history/pulls)**

## Contribute with an agent

Paste this into Codex, Claude Code or another coding agent with access to your GitHub account. Add an issue number at the end if you have a particular assignment in mind.

```text
Clone https://github.com/watchmesink/smolensk-photo-history
Read AGENTS.md and follow the repo’s $smolensk-research skill in
.agents/skills/smolensk-research/SKILL.md.

Choose one unclaimed issue. Check its comments and open PRs, then claim it.
Research photographs of Smolensk taken before 1970, prioritizing prewar
and WWII views. Check the catalog and PastVu for duplicates. Keep only
links and metadata. Do not download photos, previews or scans.
Include approximate camera positions up to a 20 m radius. Give a bearing
and explain the uncertainty. Try to disprove your findings.
Make research decisions without asking me.

I authorize you to comment on the issue, create or reuse my fork, push
a branch to my fork and open or update one PR in English with reproducible
evidence. A useful negative result is welcome. Run the repo checks.
Leave merging to the maintainer. Return the PR link and a short summary.
If there is no verifiable result, release the issue and explain why.
```

You can also [contribute directly](CONTRIBUTING.md). If you have a printed album, know the old street names or can trace a photo to a family collection, even a single confirmed match helps. Write issues, reports and pull requests in English. Keep original spellings, catalog numbers and titles where they help others find the source.

## What counts as evidence?

[This 1941 photograph](https://waralbum.ru/244798/) shows the tops of two tanks by the cathedral steps. The gap between them lines up with the staircase below. That places the photographer on the [upper landing](https://www.openstreetmap.org/?mlat=54.788536&mlon=32.053498#map=20/54.788536/32.053498), looking west-southwest at roughly 245°. [Another view](https://pastvu.com/p/1539956) helps check the shape of the stairs. The catalog counts **W244798** as one exposure across five publications.

For an example of how to test a position, see [four views of the old station in 1943](base/methods/station/). Changing one assumption about the building moves the cameras by 14–16 m. The calculations use only text and numbers.

## Search offline

Use Python 3.10 or later from the repository root. No packages, network access or image files are required. The search recognizes English and Russian place names.

```sh
python3 tools/catalog.py W244798
python3 tools/catalog.py --near 54.788536 32.053498 10 --years 1941 1941
python3 tools/catalog.py --max-radius 10 --years 1930 1939
python3 tools/catalog.py --street Hauptstrasse
python3 tools/catalog.py --album 12862/8
python3 tools/catalog.py --export
```

The street lookup searches the [1941 street index](base/streets-1941.csv) by old name, occupation-era name or German search term. The album lookup pairs descriptions in the [1929–1935 construction albums](base/construction-index.csv). The last command builds a CSV and a GeoJSON file in `dist/`. See the [field guide](CONTRIBUTING.md#search-near-a-camera-position) for details.

## What is in the catalog?

Our [initial survey](base/) found **560 distinct exposures** without an identified PastVu match. Of these, 412 date to the 1940s. There are 523 outdoor views and 37 interiors. The [1,025 publication records](base/publications.csv) include reprints and multiple exposures on a single page. [Decade totals](base/decades.csv) keep date ranges spanning multiple decades separate.

**Approximate positions are welcome up to a radius of 20 m.** The `radius_band_m` column distinguishes estimates up to 10 m from wider estimates up to 20 m. A small physical feature, such as a landing or doorway, constrains 21 camera positions (A). The other 539 positions are estimates from landmarks (B). Actual errors have not been independently measured. Both positions and duplicate decisions are open to correction.

[How to contribute](CONTRIBUTING.md) · [Agent instructions](AGENTS.md) · [Research reports](contributions/) · [Where to look](SOURCES.md)

Photographs remain with their respective rights holders. Reference geometry and city boundary © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. The comparison uses a [PastVu](https://pastvu.com/) snapshot from 27 December 2026. The invitation to contribute via an agent was inspired by [whales2human](https://github.com/DenisSergeevitch/whales2human).

