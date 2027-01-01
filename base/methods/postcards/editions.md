# Repeated sequences in СОМ 14948

The [museum index](../../museum-index.csv) lists 293 objects. We examined three kinds of repetition. Each produces a different risk when counting new exposures. The descriptions and material notes come from the [State Catalog snapshot](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e). We did not inspect the museum scans. The matches between independently published photographs are recorded separately.

## Early 1930s

Eight successive descriptions at **18–25** repeat exactly at **261–268** after whitespace normalization. Five pairs also repeat the recorded dimensions. The second group specifies color printing. The first leaves color unstated. A second printing could use the same negatives or different photographs.

* [18](https://goskatalog.ru/portal/#/collections?id=6610237) and [261](https://goskatalog.ru/portal/#/collections?id=6610498) name the municipal health insurance office on Soboleva and give 11 × 15. The years 1914–1917 refer to the institution. A building could still be photographed years after the office closed. The date and color information cannot settle whether one negative was used twice.
* [20 and 21](../../museum-index.csv) both describe Nikolsky Gate. The recorded dimensions are transposed. The second run preserves the switch in proportions even though the dimensions of item 264 differ slightly. Check the tram opening against [one view](https://pastvu.com/p/784272) and [another](https://pastvu.com/p/784274).
* Items 16 and 17 describe the junction of Bolshaya Sovetskaya and Bolshaya Proletarskaya. Item 269 adds a reference to early 19th-century architecture and has smaller dimensions. The [anatomical building in 1930](https://smolgazeta.ru/events/20090-smolenskomu-gosudarstvennomu-medicinskomu.html) offers a separate comparison for items 24 and 267. The street is known. A location at today’s anatomical building on Krupskoy would require independent evidence.

## Copies of occupation postcards

**92–99** and **286–293** have eight related subjects in the same order. Interpreting the dimensions as height followed by width gives upright, horizontal, upright, upright, upright, upright, horizontal, horizontal in both groups. The larger prints vary between 8 × 11.5 and 8.5 × 11 along the short and long axes. The smaller prints are 6.5 × 9. Two consecutive descriptions of a single tower remain ambiguous. The sequence cannot distinguish a swap of the two prints.

The [occupation register](README.md) compares public reproductions with individual catalog entries. [Item 106](https://goskatalog.ru/portal/#/collections?id=6610631) fits the title of [the washing scene](https://pastvu.com/p/1283497). For [110](https://goskatalog.ru/portal/#/collections?id=6611066), the junction with signs and a tank in [P430041](https://pastvu.com/p/430041) fits the hotel caption much better than the westward [P863588](https://pastvu.com/p/863588). See the [square comparison](square.csv).

## Color postcard editions

The [Gagarin museum set](other-sections.md) provides eight further subjects, including a hotel card dated 1959. Its descriptions preserve the subject names omitted in the short titles.

[editions.csv](editions.csv) aligns **85 museum objects** under 17 subject labels, including an unresolved label for a monument to the heroes of 1812. The numbers are item suffixes within СОМ 14948. The links are possible comparisons. For a lookup run `python3 tools/catalog.py --series 14948/190-225`.

| Museum year | Objects | What repeats |
|---|---:|---|
| 1958 | 33 | Items 226–241 have 16 subjects. All 12 subjects in the next year occur here. The other four are the savings bank, Medical Institute, Oktyabr cinema and park. All four recur in 242–251. |
| 1959 | 37 | Three successive runs begin at [190](https://goskatalog.ru/portal/#/collections?id=6610877), [202](https://goskatalog.ru/portal/#/collections?id=6610446) and [214](https://goskatalog.ru/portal/#/collections?id=6610587). Item 259 separately names Bolshaya Sovetskaya. |
| 1962 | 15 | Two titles name Glinka. Two name a monument to the defenders of 1812 without distinguishing the Eagles and Adamini monuments. Keep those identifications open. |

[L. Stepchenkov’s survey](https://www.bipost.org/page.php?id=319) describes a repeat of the 1958 series in 1959 and substantial reuse in 1962. Entry 7 gives a 14-card color set dated 9 June 1962, order 313. The differing subject lists in the museum are consistent with reuse of a selection. The inventory order cannot prove the contents of a complete retail set.

* Compare the same spot within the three 1959 runs. Items 212 and 213 omit the architect, but the order supports two different monuments. The dimensions at 222 and 223 are transposed relative to the preceding runs. Check a reverse or mount before interpreting this as a change of exposure.
* PastVu dates the [Bolshaya Sovetskaya card](https://pastvu.com/p/242751) to 1957, gives a printing date of 5 February 1959 and reports a 1958 first edition. The [1965 version of the subject](https://pastvu.com/p/1286737) has different traffic. Five museum entries use the street by the hotel as a candidate. The [Lenina Street card](https://pastvu.com/p/402097) also carries the February 1959 date. The three consecutive sets suggest the same stretch by Glinki Street. These eight scene markers stay in the review queue.
* Two comparisons go beyond captions. The [1959 hotel](https://pastvu.com/p/402103) and [1962 hotel](https://pastvu.com/p/244926) share the same bus and group of people. [Two](https://pastvu.com/p/246628) [prints](https://pastvu.com/p/402104) also repeat the House of Soviets. Both pairs were already grouped in [pastvu-pairs.csv](../../pastvu-pairs.csv). The [1970s hotel view](https://pastvu.com/p/242748) is separate. The [Kutuzov card](https://pastvu.com/p/402101) reports a July 1958 counterpart that still needs a direct comparison.

The [offline tests](../../../tools/test_project.py) check all 85 assignments against year, subject and inventory code. No new photograph was counted from an edition match alone.
