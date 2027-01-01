# Tracing sources via Old Smolensk

Start with the [article index](index.csv) or the [chapter guide](chapters.csv) to the 2015 edition of *Smolensk under Occupation*. They add **zero** photographs to the map. The original domain changed hands. Use the dated archive captures in the table.

## Find a starting point

Run these commands from the repository root. They use the CSV files offline.

```sh
python3 tools/old_smolensk.py --page 369
python3 tools/old_smolensk.py --period wartime --related 3260
python3 tools/old_smolensk.py --forum 8622201
python3 tools/old_smolensk.py --journal sirjones/1503039
python3 tools/old_smolensk.py --goskatalog 11217737
python3 tools/old_smolensk.py --pastvu 347305
python3 tools/old_smolensk.py --issue 55
python3 tools/old_smolensk.py Прокудин
```

The index covers 178 articles read in the archive. We selected material on photographs, source collections, street names and topographic clues for Smolensk through 1979. The period describes the main topic. A collection may span several periods, include outlying towns or continue into the 1980s. Check the date and place of each image separately.

Each row contains the original post number, an English subject, an archived URL, the original heading and an optional related issue. The remaining fields record links found in the article body. They omit comments, page offsets, private keys, media and links to the site's own post. Numbers are separated by spaces. The 377 links between articles are directional. The other fields identify 130 distinct Smolensk forum posts, 34 PastVu records, three State Catalog objects and 34 LiveJournal posts. A journal reference such as `sirjones/1503039` means [this article](https://sirjones.livejournal.com/1503039.html). An article may link to more than one view of a subject.

The chapter guide follows the starts of 23 sections in the [table of contents on page 435](https://web.archive.org/web/20180823144222/http://old-smolensk.ru/?p=25487). Each end is the page before the next section or the contents page. **We chose the topic leads.** They include maps and views from other years that may help locate a scene. Only claim a credit in the book when the actual page supports it. For the other edition record the year and check pagination again.

## Two collections named on page 4

- Igor Trapeznikov. Follow [the interview about his postcards](https://www.rabochy-put.ru/society/19770-privet-iz-smolenska.html) and [the archived notice](https://web.archive.org/web/20260119232120/https://old-smolensk.ru/?p=3899). Look for a publisher, negative or plate number. The foreword does not assign individual plates.
- Grigory Pernavsky. His [first walk](https://sirjones.livejournal.com/1488317.html) and [second walk](https://sirjones.livejournal.com/1503039.html) through the occupied city supply building names and map references. The first credits the forum community. [PastVu 250215](https://pastvu.com/p/250215) cites item 828706 in his journal's album. The second walk dates its last aerial to 8 August 1941. The [archived discussion](https://web.archive.org/web/20240807154938/https://old-smolensk.ru/?p=3960) uses 10 August and cites the inscription on a print. Keep both readings until the original is identified. See [issue 36](https://github.com/watchmesink/smolensk-photo-history/issues/36).

## Three traps when counting

1. **Album positions change.** The [January 2014 notice](https://web.archive.org/web/20260214043018/https://old-smolensk.ru/?p=3260) reports 1,551 wartime photos. The [study of Khasan Pond](https://web.archive.org/web/20260114064514/https://old-smolensk.ru/?p=25874) specifies item 288 of 1,548. In the version reviewed here, item 288 reappears as [PastVu 1995201](https://pastvu.com/p/1995201). The damaged house, women and waterline agree. A match for one position does not guarantee the order elsewhere. The [Andreyev railway club article](https://web.archive.org/web/20260307055622/https://old-smolensk.ru/?p=19967) cites a horizontal 800 × 553 print at position 898. The present item at 898 is a vertical tank view. Our `A0889` shows the club sign and has the expected proportions. Treat that correspondence as provisional.
2. **Updated posts may describe the same album.** The [original bridge notice](https://web.archive.org/web/20260316051058/https://old-smolensk.ru/?p=3600) and its [later update](https://web.archive.org/web/20251118162824/https://old-smolensk.ru/?p=13983) both cite post 8622201 and 124 pictures. Start with the update and trace one crossing in [issue 11](https://github.com/watchmesink/smolensk-photo-history/issues/11).
3. **Years and editions overlap.** The [1945–1970 album](https://web.archive.org/web/20240620083622/https://old-smolensk.ru/?p=12773) reports 575 items. The [1970s and 1980s album](https://web.archive.org/web/20260120000043/https://old-smolensk.ru/?p=12860) reports 494. Both could include 1970. A separate [1968 graduation album](https://web.archive.org/web/20250326180257/https://old-smolensk.ru/?p=20568) contains 30 views which Amelin thought might come from postcards. See [issue 55](https://github.com/watchmesink/smolensk-photo-history/issues/55).

### A page to verify

[Forum post 9574945](https://forum.smolensk.ws/viewtopic.php?p=9574945#p9574945) points to page 353 for the cab windows of a damaged STZ-5 tractor. Check the edition and the caption on the page before recording a match. The nearby attachments [714.jpg](https://forum.smolensk.ws/viewtopic.php?p=9574916#p9574916) and [715.jpg](https://forum.smolensk.ws/viewtopic.php?p=9574957#p9574957) have their own filenames. Their numbers cannot establish the position of a print in an online album.

The [album comparison](../amelin-albums/) traces 98 PastVu links to Aml and other contributors and reconstructs the order of the 1968 class album.

Use the [book credit and reprint lookups](../../README.md#books-and-possible-reprints) before proposing a photograph.
