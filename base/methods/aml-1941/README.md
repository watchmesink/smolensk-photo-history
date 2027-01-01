# Aml's wartime compilation

[Open the album](https://smolensk-production.up.railway.app/album.html) · [Browse the unplaced files](https://smolensk-production.up.railway.app/album.html?show=open) · [See the mapped groups](https://smolensk-production.up.railway.app/?q=Военный+альбом+Aml) · [Download the index](album.csv)

[Aml's public post](https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095) leads to the compilation of Smolensk Forum pictures under 1941–1945. The 1,548 file links were checked against the entire album in two passes on 1 January 2027. Every identifier matched the earlier order. This compilation is distinct from the [older album attributions](../amelin-albums/) and from the two print editions of *Smolensk in Occupation*. Do not infer a page in the book or the year of an exposure from membership in this set.

## Finding an item

- Use the stable, four-digit file number. [A0562](https://smolensk-production.up.railway.app/album.html?id=A0562) preserves the archive caption for Nerling’s March 1943 photograph of the bookshelves. It provides evidence to [locate a second picture in the bishop’s compound](../err/).
- [55 sheets](https://smolensk-production.up.railway.app/album.html?show=sheets) have [199 individually addressable frames](https://smolensk-production.up.railway.app/album.html?show=frames). The full sheet stays accessible with each detail. Fractions in `crop` give the left, top, right and bottom edges from the upper left. The label `UA0907a` means the first frame identified on file 907. The same three prints appear on [741](https://smolensk-production.up.railway.app/album.html?id=A0741) and [907](https://smolensk-production.up.railway.app/album.html?id=A0907), with the same handwritten print dimensions. The two prints on 742 recur on 908. `also_as` records these five additional panel references. These rows add no exposures.
- A file can contain multiple places and multiple files can lead to one atlas group. A sheet qualifies for the mapped filter if any of its frames has a link. The other frames can still be located separately. Filter the frames by searching for the sheet number.
- Each standalone item and frame has a subject description. `title_original` is the Russian display text, including editorial descriptions where captions are absent. Rows marked `art`, `film` or `outside` record known exceptions. The remainder includes unverified material. A label `photo` alone does not establish a date, an original negative or a location in the city. For example, [file 968](https://smolensk-production.up.railway.app/album.html?id=A0968) is at a sign giving the distance **315 km** to Smolensk.

## Relationships

`atlas_id` refers to [the consolidated map](../../atlas.csv). Look there for date ranges, azimuths and the distinction between scene and camera. An empty field leaves the file available in the album without a map pin.

| Field or value | Interpretation |
| --- | --- |
| `publication` | A source of an existing additional photograph, including reprints under another primary ID. Check [publications.csv](../../publications.csv). |
| `comparison` | Use the linked PastVu item to compare the subject or print. Retain the original ID even if the group has a different representative or the PastVu pin is pending. |
| `related` | Same landmark or survey area. A match between exposures is uncertain. Check the different perspectives in A0040, A0041 and A1138. |
| `pastvu_ids` | Comparison targets, sometimes multiple reprints or neighboring frames. [A1264](https://smolensk-production.up.railway.app/album.html?id=A1264) aligns better to [302111](https://pastvu.com/p/302111) than to [759039](https://pastvu.com/p/759039). Keep both. |
| `inliers`, `mutual` | For the best candidate by inlier count, geometrically consistent points and mutual feature matches. The source is the project’s earlier numerical observations. Blanks include references inherited through `also_as`. |

For the comparison, take up to 320 RootSIFT points on a 270 px long edge, require a two-neighbor ratio below 0.82 in both directions and fit a similarity transform with a 2 px tolerance. Compare both horizontal orientations. A1264 has 174 of 179 inliers with P302111 and 50 of 65 with P759039. Structural repetition, viewpoint changes and small crops can all mislead. A group link is a way to check a photograph and should never be used on its own to count a discovery.

## Place checks

- [A1491](https://smolensk-production.up.railway.app/album.html?id=A1491) and [UA1281e](https://smolensk-production.up.railway.app/album.html?id=UA1281e) show the same sleigh, gate, handwritten number and cross by the cathedral. There are 166 inliers among 167 mutual matches. Only the buildings align with [457133](https://pastvu.com/p/457133) and [787344](https://pastvu.com/p/787344). The album points to the winter view for comparison. No additional exposure was counted.
- [UA0131f](https://smolensk-production.up.railway.app/album.html?id=UA0131f) and [A1093](https://smolensk-production.up.railway.app/album.html?id=A1093) show the [monument with the eagles](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/pamyatniki/pamyatnik-blagodarnaya-rossiya-geroyam-1812-goda/) from different angles. Check the narrow end of the rock, ledge, plinth and foliage. The rock distinguishes this site from the obelisk to the Sofia Regiment.
- The printed captions on [398](https://smolensk-production.up.railway.app/album.html?id=A0398), [399](https://smolensk-production.up.railway.app/album.html?id=A0399) and [402](https://smolensk-production.up.railway.app/album.html?id=A0402) name Bazarnaya Square and give today's Kolkhoznaya Square. [400](https://pastvu.com/p/182015), [401](https://pastvu.com/p/182009) and [404](https://pastvu.com/p/182010) have similar captions but show parts of the adjoining Sennaya market. The shared scene marker covers both trading areas. The three close-ups have no camera bearings.

## Publication

The repository contains text and links. The project maintainer approved a separate, static Railway collection for this particular album. It serves 1,545 source JPEG files and separately labeled frame details. The web client uses small WebP previews for the grid. The original copies retain their source dimensions and file bytes. `sha256` covers the served file or the individual crop. `thumb_sha256` covers its WebP preview.

Three items (A0798, A0800 and A0801) have explicit editorial restrictions in their metadata. They are references only, with no hosted image or thumbnail. The index omits embedded contacts, Google sharing keys and temporary preview URLs. Rights remain with the respective rights holders. This collection does not grant permission to redistribute images.

To contribute, use the index, public captions, and material you already have permission to use. Include a file or frame number, location evidence and a PastVu comparison. Follow the [research rules](../../../AGENTS.md). Do not add media files, sharing keys or temporary URLs to the repository.
