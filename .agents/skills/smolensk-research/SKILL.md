---
name: smolensk-research
description: Use for a single Smolensk historical photo research task. Claim an issue, trace sources, test the date and camera position, check for duplicates and prepare one reproducible pull request.
---

# Research one set of photographs

Work from the root of a clone of `watchmesink/smolensk-photo-history`. Read AGENTS.md, CONTRIBUTING.md and SOURCES.md. Keep only links and text metadata. Write in English and retain searchable original names and inventory codes.

## Choose a scope

- Inspect issues, assignments, comments, open pull requests and `contributions/`. Match the collection, inventory range and location. A street may have had several names. Follow the requested issue number when available.
- With permission to comment, write **Claiming** and give the precise range you will cover. Read the thread again. If someone got there first, defer to the earlier claim. Choose another available task unless the contributor specified a particular issue. If there are no open scopes, describe a new one locally. Only create issues if explicitly authorized.
- Start a separate branch from the latest upstream `main`. See CONTRIBUTING.md for browser and CLI instructions. Do not write to the upstream repository.

## Test your findings

1. Decide what would distinguish a candidate from the closest known exposure. Record the collection, identifiers, pages, search boundaries and links to original records. State where access was limited. Do not download images, previews, scans or map tiles.
2. Try historical and foreign spellings such as Смоленскъ, Smolensk Russland, Szmolenszk and Smoleńsk. Compare old and modern place names. Check that the view is inside Smolensk itself.
3. Search `base/photos.csv`, `base/publications.csv`, `contributions/` and PastVu, including unplaced photographs. Use `python3 tools/catalog.py --near LAT LON 100 --years FROM TO`. Inspect the closest credible alternative. When visual material is already available, compare overlaps, silhouettes, shadows, people and vehicles. A change of format or tint alone proves little. Label text-only comparisons.
4. Use two independent landmarks or a tight physical constraint. Test other positions along and across the line of sight, including one just outside 20 m. Repeat the calculation without a disputed landmark. Near central Smolensk, 20 m is roughly 0.000180° of latitude or 0.000311° of longitude. Include approximate positions if you can justify the bearing and a radius up to 20 m. Use `radius_m` to report your estimate. An estimate of 11–20 m is useful even if a more precise fix is impossible. A caption naming a church does not locate the photographer.
5. Include only well-supported new exposures in `photos`. For an unresolved date, direction, position or duplicate, document the case in `findings`. A confirmed match, a correction or a reproducible negative result can stand alone. Access failures alone do not justify a PR.

## Return the result

Create one report from an example. Run `python3 tools/check.py`, inspect the diff and recheck the issue discussion and open PRs. If authorized, push only your research branch to the contributor’s fork. Open or update one PR using the template. Explain what you decided, how to check it and which issue it covers. Leave merging to the maintainer. Return the PR link, counts of new exposures, duplicates and unresolved cases. If stopping without a PR, release your claim with a brief explanation when comments are authorized.

