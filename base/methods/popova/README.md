# A house, two stove records and the 1919 photographs

Four dated prints describe a house on Shklyannaya Hill in Smolensk. [The inventory](inventory.csv) links them to the same acquisition as a group of city churches. The two exterior views already have catalog IDs. The two stove records support **one provisional interior marker**. The second stove record remains a comparison.

## Verify the numbers

Run `python3 base/methods/popova/check.py` from the repository root. The optional argument is the JSON response to this [Commons metadata request](https://commons.wikimedia.org/w/api.php?action=query&pageids=96147046%7C96147107%7C96147131%7C96147145&prop=imageinfo&iiprop=size%7Ctimestamp%7Csha1%7Cmime%7Ccomment&iilimit=max&format=json&formatversion=2&maxlag=5). Only the file records and upload comments are needed. [The recorded values](house.csv) contain no media.

The [2021 export](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e) has **128** records matching СОМ 14392 in data_17. A second search of the full text of sections 9, 14, 15, 16 and 17 for the museum prefix and number gave the same 128 matches. The [city index](../../museum-index.csv) covers the 84 found within /1–94 and /179–184. The other 44 include Aleksino, Nikolo-Pogoreloye, rural estates and some uncertain titles. The highest observed suffix is /195. The script prints all intervening gaps. A missing number in this export does not imply a lost print.

Sixteen records share acquisition act **1579, 15 February 1963**, and the field `obtainingSource` reads Попова Н.И. The museum’s own system identifies these as a continuous run from 125520 to 125535. This sequence puts /184 immediately after /18 and brings /6, /8 and /9 to the end. Fourteen of the sixteen give 1919 as the date. The act records provenance. It does not identify a photographer, and the sequence cannot demonstrate a walking route.

| Museum inventory | State Catalog link | Registration number | Commons ID | Description and action |
|---|---|---:|---|---|
| СОМ 14392/8 | [21951470](https://goskatalog.ru/portal/#/collections?id=21951470) | 21818673 | [96147046](https://commons.wikimedia.org/?curid=96147046) | Courtyard, a central portico over the entrance. C96147046. |
| СОМ 14392/9 | [21951529](https://goskatalog.ru/portal/#/collections?id=21951529) | 21818616 | [96147107](https://commons.wikimedia.org/?curid=96147107) | Street, two roofed gateposts, wall and end of the house. C96147107. |
| СОМ 14392/10 | [21951604](https://goskatalog.ru/portal/#/collections?id=21951604) | 21818545 | [96147131](https://commons.wikimedia.org/?curid=96147131) | Tiled stove, 416 × 600 file. GK21951604 represents the subject. |
| СОМ 14392/11 | [21951679](https://goskatalog.ru/portal/#/collections?id=21951679) | 21818473 | [96147145](https://commons.wikimedia.org/?curid=96147145) | Tiled stove, 421 × 600 file. Keep in review. |

The museum date **20 October 1919** agrees with all four filenames. The generic earlier date on Commons conflicts. The two stove prints measure 15 × 10.5 cm, with identical captions. Different byte counts, checksums and a five-pixel difference in width establish two digital files. A pair of scans of one negative could also produce those differences. Compare the joint where the front tiles meet the side of the stove and the width of the end face before splitting them. [Petrov’s 1919 stove](https://pastvu.com/p/357803) is at St Abraham’s Monastery. Compare that one with /31, /32, /182 and /183 instead.

## Can the house be located more closely?

The [regional library’s street history](https://detlib-smolensk.gov67.ru/chitatelyam1/stranichka-kraeveda/smolensk/virtualnoe-puteshestvie-po-gorodu/) connects the old hill name with Lavochkina Street. [GASO Р-2573, inventory 1, file 1, folio 43](https://gaso-smolensk.ru/wp-content/uploads/2024/10/6-f-r-2573-op-1-d-1-l-43.pdf), part VIII, lists МОПР as Шклянная гора and Ново-Мопровская as Новая Шклянная гора. [Nearby lanes](https://drygoi-smolensk.ru/materials/geniy-mesta-na-shklyannoy-gore_17984/) complicate the attribution. [The foreground road](https://pastvu.com/p/359648), [view across the tracks](https://pastvu.com/p/529247) and [older panorama](https://pastvu.com/p/341579) locate the slope but give no secure match to either gatepost. All three pins indicate the hillside.

[GASO fond 65](https://gaso-smolensk.ru/f-65-smolenskaja-gorodskaja-uprava-g-smolensk-08-11-1871-1917/) lists house registers. The [inventory portal](https://portal.gaso-smolensk.ru/page/portal/opisView.jsf?id=62) was unavailable during the check. The [technical inventory bureau](https://gaso-smolensk.ru/f-r-2943-gosudarstvennoe-predprijatie-smolenskoe-oblastnoe-bjuro-tehnicheskoj-inventarizacii-administracii-smolenskoj-oblasti-smolensk-1943-2003/) finding aid describes personnel and salary records. Neither source supplied a building number.

## Check the churches against Petrov

[45 PastVu cards](petrov.csv) credit N. S. Petrov in 1919 and cite the Institute for the History of Material Culture archive via D. A. Ivochkin and I. A. Trapeznikov, *Return to Smolensk* (2015). They offer comparisons for nearly every church in the 1963 acquisition. The records alone cannot demonstrate a shared negative.

| Inventory suffix | Visual control and decision |
|---|---|
| /6 and /184 | Compare [the belfry and low chapel](https://pastvu.com/p/357265) with [the cemetery side](https://pastvu.com/p/357263). Both titles name Ascension Convent. The longer caption on /6 could describe part of the same view. |
| /13 and /14 | The [southern view](https://pastvu.com/p/356159) shows the apses at the right and a small doorway along the side. [The arcaded stair](https://pastvu.com/p/356160) belongs to the adjoining Varvara complex. The [western addition](https://sobory.ru/article/?object=00079) and [later restoration](https://arheologija.ru/smolensk-tserkov-petra-i-pavla/) make the present west portal an unreliable control. Do not equate the main entrance with the southern doorway. |
| /15 and /19 | [The Annunciation church](https://pastvu.com/p/361491) matches the year 1774 in /15. The tentative caption on /19 mentions the fortress wall. Test [the church above Dnieper Gate](https://pastvu.com/p/365629). The museum dates /19 to 1917–18 and the print stays unplaced. |
| /16 and /17 | Compare the round windows of [the apses](https://pastvu.com/p/355527) and the edge of [the entrance beside the belfry](https://pastvu.com/p/355523). The latter combination is a particularly close match. |
| /18 | [Petrov’s print](https://pastvu.com/p/367379) names the remains of St Basil. The museum names the wider monastery. Check the two figures on the far edge and snow on the ground against [the earlier excavation](https://pastvu.com/p/367377). |
| /22, /23 and /28 | Compare [the parish church](https://pastvu.com/p/361487) with the [monastery cathedral](https://pastvu.com/p/357801) of the same dedication. /23 lacks a secure identification. /28 gives 1789 for the building. Check [the path beside the bell tower](https://pastvu.com/p/364586). |

All potential matches above remain outside the additional photograph totals.
