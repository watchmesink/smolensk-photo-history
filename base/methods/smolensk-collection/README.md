# Smolensk collection

[Browse the files](https://smolensk-production.up.railway.app/archive.html) · [See the mapped subset](https://smolensk-production.up.railway.app/?q=Собрание+Smolensk) · [Help place a photograph](https://smolensk-production.up.railway.app/archive.html?show=open)

This is the public, file-level finding aid for the shared collection **Smolensk**. Each record preserves its source folder and filename. Search for the code on the website, for example [B06-002](https://smolensk-production.up.railway.app/archive.html?id=B06-002) or [T18-006](https://smolensk-production.up.railway.app/archive.html?id=T18-006). The site also accepts the corresponding album or map ID. The original sharing key and provider-specific URLs stay private.

## Scope of the first release

The folder listing had 1,035 files. A second listing of large folders recovered 138 entries missing from the first pass. The nine text or office files, including six PDFs, are outside the picture inventory. The PDFs were consulted privately. No page scans or OCR transcripts are included.

| Source section | Image entries |
| --- | ---: |
| Main folder | 39 |
| Мосты | 293 |
| Смоленские танки and its subfolders | 694 |
| Total | 1,026 |

Of these, 976 entries have a display file. There are 933 photographs, 26 backs of prints and 17 sheets. Byte-identical files share one of 945 full images and one of 945 WebP thumbnails on the project's separate [media service](https://smolensk-archive-production.up.railway.app/). The TIFF for T07-014 is presented as a lossless full-size PNG. The remaining 50 entries consist of plans, graphics, other reference material and 16 restricted records. Those 16 include 11 versions associated with a museum rights statement, four versions of two agency images and one item with downloads disabled. No image URL is emitted for them. The service hosts copies for viewing with the archive provider's permission. Individual rights and credits remain with their holders. The repository license does not grant reuse of photographs.

The initial comparison linked 648 entries to 464 existing map records. Of those records, 227 came from PastVu and 237 were already in the additional set. The 270 unresolved entries are leads. Their folder labels may suggest a subject, but some files depict other cities, other stretches of a road, or material copied from a nearby folder. The 15 unresolved multi-image sheets need review by panel. The separate comparison set includes two further sheets from the Berlin folder. The import itself adds zero new exposures to the baseline. Future work can establish new exposures separately. Use the tables for current links.

## Additions after the initial comparison

[placements.csv](placements.csv) records the first-source file for each new exposure, other prints, the closest five PastVu candidates in a second search covering 6,511 local descriptor rows, and a short comparison with controls. Scores rank candidates. They do not measure certainty about dates or identity. To inspect an exposure, search the atlas for the file code or join its `atlas_id` to [photos.csv](../../photos.csv). The public record gives the date basis, coordinates, camera or subject distinction, references and bearing where supported. Several different photographs can share the same approximate position.

- **Cathedral Hill, [issue 76](https://github.com/watchmesink/smolensk-photo-history/issues/76).** The initial 84 linked T18 files and the 14 remaining files account for the entire 98-file folder. We identified twelve additional exposures from the latter group. There was one previously registered portrait and one second print of T18-056. The extra pass compared each file to more than 570 nearby or related views as well as doing the city-wide search. The 27 Berlin controls in U04 remain outside the city layer.
- Compare [Waralbum 244798](https://waralbum.ru/244798/), the [local account of the tanks](https://smol.aif.ru/society/205828) and the [positions on the map](https://smolensk-production.up.railway.app/?q=T18&view=gallery). These sources support an occupation-period interval. They do not date every print to 1941. In T18-001 the years on the border refer to a car model. T18-036 matches [the existing photograph](https://smolensk-production.up.railway.app/?id=O918351323416) with 154 of 160 mutual matches under a projective check. The original, more restrictive similarity fit remains in the table. The two prints T18-056 and T18-092 agree at 703 out of 706 mutual features, in contrast to T18-057 with a different car and angle.

## Files and joins

- [sections.csv](sections.csv) records the 57 nonempty source sections with their original folder hierarchy. B codes denote bridges, D the parent folder, T and U the equipment folders. The number after the hyphen is the fixed inventory sequence. Documents can leave gaps.
- [items.csv](items.csv) has one row per graphic. The four statuses are `mapped`, `open`, `sheet` and `context`. The latter includes map references, backs, art and geographic controls. Titles in Russian reflect map descriptions, identifiable album items, direct observations or explicit folder hints. A leading apostrophe protects filenames that otherwise start with a spreadsheet formula character. Remove that one prefix to find the original. `atlas_id` joins [the map](../../atlas.csv) and `aml_id` joins [the Aml inventory](../aml-1941/album.csv). Keep the map's date range, location class and uncertainty. A backlink alone does not establish a date or bearing. A row marked `placement` has a new exposure audit in the placements table.
- `full` and `small` are relative paths on the media service. Dimensions and size refer to the full display copy. `sha256`, `thumb_sha256` and `input_sha256` describe the full, small and source files. Empty paths denote reference-only records. `same_file_as` gives the earlier ID for byte repeats.
- [prints.csv](prints.csv) lists direct pairs in this collection. The first release has 247 pair links covering 366 entries, including crops and marked copies. A positive crop value means that the second item is a detail, a negative one that the first is. Zero means no large difference in coverage was identified. A row can point to an identical file, including the back of a print. Review changeable details such as figures and vehicles before assigning a pair.

## How comparisons were made

Previously available SSCD vectors and local descriptors supplied candidate matches across PastVu, Aml and other collections. A second pass retrieved partial views by local features. For each candidate, mutual RootSIFT neighbours at a distance ratio of 0.82 were fitted with a robust similarity transform, including a separate reflected search. The usual inlier tolerance was 2.4 pixels at the working feature scale. The table gives the inlier count, total mutual matches, fraction of each image covered by the convex hull of inliers, fit residual and reflection flag. A missing similarity score means that the local feature search supplied the match. The metrics are diagnostics, not probabilities.

The automatic screen requires consistency across the picture. For example, one path accepts at least 45 inliers, over 89% agreement, at least 11.8% coverage on the smaller footprint and a residual below 0.76 pixels. Lower-count candidates require corroborating image similarity. A targeted visual pass reviewed crops, changes of aspect ratio and conflicts. The visual decisions retain the original geometric measurements. Strong matches may still be wrong. [T33-004](https://smolensk-production.up.railway.app/archive.html?id=T33-004) and [T33-005](https://smolensk-production.up.railway.app/archive.html?id=T33-005) show why. The camera hardly moved but the pedestrians did. The two photographs are kept separate.

`comparison_id` identifies the matched image. It can be a map member, publication, Aml entry or a numbered source cited in `comparison_url`. Some comparisons have an Aml ID but no resolved point. `via` is one explicit step through a verified print in this collection. Folder names, similar file sizes and shared landmarks alone never create a join. Use `atlas_id` for distinct mapped records and `sha256` for distinct files. Neither file counts nor the number of unplaced items estimates the gain over PastVu.

## Contributing

Use [the contributor guide](../../../CONTRIBUTING.md) and work on a bounded group of IDs. Cite a public text source, identify stable features, state whether the pin represents a camera or a subject, and check nearby records as well as geographically misplaced versions. Cite related frames even when the outcome is inconclusive. Keep media, private links, sharing tokens and contact details out of Git. The web tests check IDs, joins, pairs, publication status, asset paths, folder totals and both directions of navigation. Run `npm run check` from [web](../../../web/).
