# Smolensk in the 1905 Upper Dnieper volume

The [State Public Historical Library](https://elib.shpl.ru/ru/nodes/166) holds volume 9 of *Russia. A Complete Geographical Description of Our Fatherland*. The preface on [page IV](https://elib.shpl.ru/ru/nodes/166#mode/inspect/page/6/zoom/4) is dated March 1905. The publication year gives the latest possible date for these photographs. Where 1860 appears as the start of a broad range, it is a search convention. The book gives no year of photography for those views.

The table covers twelve illustrations on three pages. Ten have distinct mapped entries in our working catalog, including three already present at the start of this check. One is also on PastVu. One has an unresolved city attribution. Other copies may exist. Some of the printed illustrations show retouching.

[Page 367](https://elib.shpl.ru/ru/nodes/166#mode/inspect/page/389/zoom/4) · [First plate](https://elib.shpl.ru/ru/nodes/166#mode/inspect/page/399/zoom/4) · [Second plate](https://elib.shpl.ru/ru/nodes/166#mode/inspect/page/401/zoom/4)

| Print | Catalog or comparison | How to tell |
|---|---|---|
| p. 367 | JGP00 | N. N. Ostankovich is credited under this image. The apses, two drums and belfry line up from the northeast. Compare the rooftops against [167699](https://pastvu.com/p/167699). |
| 1 | [2272059](https://pastvu.com/p/2272059) | Match. The wider plate includes the belfry and boats missing in the journal crop. Compare the small roofs below the church, gaps between the trees, distant domes and riverbank. |
| 2 | JGP02 | The cathedral belfry projects beside the east turret at Dnieper Gate. Compare the [gate and bridge](https://pastvu.com/p/168969) and [front view](https://pastvu.com/p/1206988). The [wooden crossing](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/ostatki-starogo-mosta-cherez-dnepr/) replaced an earlier bridge lost in 1874. |
| 3 | JGP03 | The same long two-storey building, gable and shed occur in [342999](https://pastvu.com/p/342999). The roof corner has shifted relative to the cathedral and the photographer included the garden fence. The [history of the viaduct](https://web.archive.org/web/20260314090456/https://old-smolensk.ru/?p=18476) dates it to 1901. This bound depends on the viewpoint. |
| 4 | JGP04 | The plate names both hills. Match the profile of Kazanskaya Hill, the right-hand church and the river bend with [1062812](https://pastvu.com/p/1062812) and [170810](https://pastvu.com/p/170810). The observer may have been on the water near the ferry. |
| 5 | JGP05 | Both spires are complete. Compare the [pond view](https://pastvu.com/p/274573), [parish houses](https://pastvu.com/p/247095) and [building dates](https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/religioznoe-nasledie/rimsko-katolicheskij-kostel-neporochnogo-zachatiya-presvyatoj-devy-marii/). The road splits differently against the doorway. |
| 6 | SBY296169 | [Sobory](https://sobory.ru/photo/296169) also reproduces this view of the Ascension Convent. JGP06 is a second publication of that record. |
| 7 | JGP07 | The view between trees identifies the [1812 monument](https://pastvu.com/p/1386299). The shadows hide the useful details at the base. Scene pin only. |
| 8 | JGP08 | A different view of the monument, during the fire society’s 25th anniversary in 1899. The crowd obscures the base. Scene pin only. |
| 9 | JGP09, excluded | The city attribution is open. The decorative brick theatre with paired towers differs from the [summer theatre](https://pastvu.com/p/168971), [Theatre Square](https://pastvu.com/p/322428) and the [wooden People's House](https://web.archive.org/web/20260412062431/https://old-smolensk.ru/?p=5657). Test the theatre in Mogilev against another dated publication. |
| 10 | JGP10 | The narrow passage at Nikolsky Gate predates the tramway. Compare [233360](https://pastvu.com/p/233360). The publication year is 1905. |
| 11 | JGP11 | Two people are visible at the Glinka monument. The pavilion entrance sits to the right of the pedestal. Relative framing differs from [231627](https://pastvu.com/p/231627) and [1371832](https://pastvu.com/p/1371832). |

## Reproduce the comparison

Run `python3 tools/catalog.py JGP03` and `python3 tools/catalog.py SBY296169`. To find the excluded repeat, search for `JGP01` in [overlap.csv](../../overlap.csv). For the tower alignment use the plate’s left and right spires as two separate points. Seasonal differences by themselves can be unreliable in a retouched print.

For print 3, positions are fractions of the width, measured from the left after cropping to the frame. In the book the central dome lies near 0.57 and the right-hand corner of the long facade near 0.71. The corner is about 0.14 frame widths to the right of the dome. In [342999](https://pastvu.com/p/342999) the corresponding positions are 0.49 and 0.55. The far belfry falls to the **left** of the corner in the book and just to the **right** of it on PastVu. This change in order is stronger evidence than the change in scale.

## Follow the journal copies

* [Sobory 229835](https://sobory.ru/photo/229835) is the source credited by [2272059](https://pastvu.com/p/2272059). The print attributed to *Русский паломник* also circulates in [two](https://ok.ru/starysmole/album/943117597721/947266127385) [albums](https://ok.ru/starysmole/album/55431756251161/971979906585) as a crop. The historical spelling of the caption and the foreground church identification vary.
* [Sobory 226229](https://sobory.ru/photo/226229) is credited by [880950](https://pastvu.com/p/880950). This is a separate subject, St Nicholas Chapel.
* Check [Sobory 227711](https://sobory.ru/photo/227711) against [O5382563813912](https://ok.ru/smolenskgu/album/984458016024/5382563813912), a view of Sts Peter and Paul from the southeast. JGP00 shows the other side. The journal issue and date still need a reliable reference.
* [Azbyka’s partial index](https://azbyka.ru/otechnik/pravoslavnye-zhurnaly/russkij-palomnik/) and the [Presidential Library’s digitization announcement](https://www.prlib.ru/node/658513) provide starting points. Absence from the partial index cannot rule out a publication. Avoid assigning the photographer credited on p. 367 to either plate without a separate credit.
