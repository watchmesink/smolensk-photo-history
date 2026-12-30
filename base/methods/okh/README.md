# Two OKH files in the Russian Ministry of Defense archive

A [forum reference](https://www.forum-der-wehrmacht.de/index.php?thread/22193-smolensk-1941-1943/&postID=511726#post511726) describes an album from 1942. The catalog of the [Russian–German digitization project](https://wwii.germandocsinrussia.org/ru/nodes/1358-delo-560-fotografii-s-vostochnogo-fronta) identifies an important overlap. The **German annotation for file 560 says its photographs are prints from file 558**. Check these together before counting any exposure.

| ЦАМО РФ, ф. 500, оп. 12451 | Archive leaves | Viewer pages | Page IDs at the two ends | What the descriptions establish |
|---|---:|---:|---|---|
| [д. 558](https://wwii.germandocsinrussia.org/ru/nodes/1356) · [German entry](https://wwii.germandocsinrussia.org/de/nodes/1356-akte-558-okh-fotos-aus-dem-ostfeldzug-soldaten-und-offiziere-in-rembertow-baranowitschi-bor) | 104 | 158 | 65147, 65372 | Eastern campaign album, 1941–1942. Rembertów, Baranovichi, Borisov, Minsk and Smolensk are all named. Subjects include buildings, monuments and residents. |
| [д. 560](https://wwii.germandocsinrussia.org/ru/nodes/1358-delo-560-fotografii-s-vostochnogo-fronta) · [German entry](https://wwii.germandocsinrussia.org/de/nodes/1358-akte-560-okh-fotos-von-der-ostfront-smolensk) | 8 | 17 | 65923, 65968 | Smolensk, soldiers, officers, buildings, fortifications and equipment. The description says that the prints lack dates and labels. |

[The page register](pages.csv) links to the public viewer. The position in the viewer, the internal page ID, a numbered archive leaf and an individual photograph are four different identifiers. In particular **175 positions give no count of new photographs**. No scan or photograph was retrieved. The link fragment uses the one-based page number. If the viewer opens at the beginning, select the listed position.

## Evidence and limits

Both language versions have the same ordered page IDs and dimensions within each file. There are 175 distinct page IDs across the two files. The dimensions describe the digitized sheets. Even a reprint of the same view could be on an entirely different sheet. The file-level cross-reference gives no page-by-page matches.

The Russian date fields for 558 read 15 January 1941 to 28 August 1942. Its German fields give 1941 to 25 February 1942. The Russian entry for 560 has no dates while the German date fields display 1 December 1942 to 18 February 1945. The German description itself calls the prints undated. Keep these discrepancies separate from the dates of individual photographs. The 4 August 1941 visit in the longer description of 558 belongs to **Borisov**.

## How to compare one group

Start with the smaller file if you already have access to the relevant material. Record the viewer page, any visible leaf number and the position on the sheet. Use an existing caption, printed locator or a physical landmark to seek the same view in 558. Compare the [fortress](../east-wall/), [railway](../station/) and [bridges](../bridges/) with the [combined catalog](../../atlas.csv). Keep buildings in the other named cities separate. A missing page or unknown position stays open. Two publications of a crop share one exposure.

To reproduce the index from the public **text** records, look for the viewer's `pages` array in each catalog HTML page. Enumerate `id`, `w`, `h` in order, starting at 1. Compare both languages and the leaf count in the description. [The offline check](check.py) validates the entire published sequence or compares it with four existing metadata pages. It reads no image files and issues no requests.
