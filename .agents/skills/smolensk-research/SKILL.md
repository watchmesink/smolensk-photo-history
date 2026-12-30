---
name: smolensk-research
description: Use for a single Smolensk historical photo research task. Claim an issue, trace sources, test the date and camera position, check for duplicates and prepare one reproducible pull request.
---

# Research one set of photographs

Work from the root of a clone of `watchmesink/smolensk-photo-history`. Read AGENTS.md, CONTRIBUTING.md and SOURCES.md. Keep only links and text metadata. Write in English and retain searchable original names and inventory codes.

## Choose a scope

- Pick a source or a research problem. Select a free batch that fits in about 30 minutes. Read assignments, comments, open PRs and `contributions/` for the same catalog numbers or stretch of street. Another contributor can work on a separate batch within the same issue.
- With permission to comment, write **Claiming** and give the precise range you will cover. Read the thread again. If someone got there first, defer to the earlier claim. Choose another available task unless the contributor specified a particular issue. If there are no open scopes, describe a new one locally. Only create issues if explicitly authorized.
- Start a separate branch from the latest upstream `main`. See CONTRIBUTING.md for browser and CLI instructions. Do not write to the upstream repository.

## Test your findings

1. Decide what would distinguish a candidate from the closest known exposure. Record the collection, identifiers, pages, search boundaries and links to original records. State where access was limited. Do not download images, previews, scans or map tiles.
2. Try historical and foreign spellings such as Смоленскъ, Smolensk Russland, Szmolenszk and Smoleńsk. Compare old and modern place names. Check that the view is inside Smolensk itself.
3. Search `base/atlas.csv`, `base/publications.csv`, `contributions/` and the live PastVu site. The offline search includes mapped PastVu cards by default. Search `--pending` separately for unplaced and late-range cards. Report corrections to existing PastVu locations in `findings`. Use `python3 tools/catalog.py --near LAT LON 100 --years FROM TO`. Try `python3 tools/catalog.py --overlap URL` or `--overlap PASTVU_ID` to check possible reprints and `--book Amelin` to find the corresponding book credits. The indexes are incomplete. Inspect the closest credible alternative. When visual material is already available, compare overlaps, silhouettes, shadows, people and vehicles. A change of format or tint alone proves little. Label text-only comparisons.
4. Aim for every distinct, mappable Smolensk exposure through 1979. Estimate where the photographer stood using street geometry, nearby views or a physical constraint. When a specific landmark or street segment is identifiable but the camera is unknown, pin the scene with class C. Leave `azimuth` and `radius_m` null for C. A camera may also have an unknown bearing or radius. There is no cutoff. Test a plausible alternative. Skip views with only city-level attribution.
5. Include new, supported exposures in `photos`. For unresolved duplicates, uncertain city, or dates possibly after 1979, keep the lead and public references in `findings`. A correction, a verified duplicate or a reproducible negative result is useful. Access failures alone do not justify a PR.

## Return the result

Create one `contributions/<issue>-<batch>.json` from an example. Use a unique prefix such as `s4-sheets-01-15-` for photo IDs and append a two-digit sequence. Run `python3 tools/check.py`, inspect the diff and recheck comments and open PRs. If authorized, push only to a branch on the contributor’s fork and open or update one PR in English. Use `Refs #N`. Include the batch, search method, evidence, uncertainties and next unchecked range. Keep the issue open. Leave merging to the maintainer. Return the PR link and counts of new exposures, duplicates and unresolved cases. Release unused claims if authorized.
