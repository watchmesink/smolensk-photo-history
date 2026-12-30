# New Buildings in Smolensk, 1929–1935

We reviewed descriptions of **187 objects** from the Smolensk Museum Reserve. Separately, we compared **223 published reproductions** in four collections. We found 73 sets of matching reproductions, including 70 on PastVu. Neither quantity measures new exposures.

## Read the two inventories

[prints.csv](prints.csv) transcribes the catalog ID, registration number, inventory code, original title, stated date, materials, dimensions and album note. The source is the [Infoculture snapshot of the State Catalog of the Museum Fund](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e). We normalized whitespace. The museum’s date range belongs to its catalog entry. It can cover a whole album. Registration numbers and IDs used in the links are separate fields.

Use `topic` to join the [paired subject index](../../construction-index.csv) on `som_12863`. The two inventories have different sequences.

* The codes run without gaps from 1 to 87 in СОМ 12862 and 1 to 100 in СОМ 12863. We found 87 corresponding subjects. Eleven entries in the first run describe an album of 77 photographs on 104 leaves. All entries in the second mention 100 on 108 leaves. We cannot infer how many prints occupied each leaf or which leaves were blank.
* Items 1–23 and 79–80 in the first inventory list matte paper. The remaining 62 list glossy paper, as do all 100 in the second. Item 35 in the first also lists film. A difference of finish can distinguish prints of a single negative.
* Thirteen titles across eight topics explicitly mention a design, including the spelling «проэкта». In three pairs only one title mentions it. Check items 30, 66 and 67 in the first run before drawing conclusions about the other copy. In particular, the [completed market on PastVu](https://pastvu.com/p/230323) cannot turn [a reproduction of the design](https://goskatalog.ru/portal/#/collections?id=6609372) into an extra street view.
* Eleven source fields on PastVu link to specific museum objects. Only these entries have `cited_by_pastvu`. For the others a similar caption suggests a subject to compare. We did not inspect the museum scans in this pass.

## First block, СОМ 12862/1–15

| First / second inventory | Subject | Result |
|---|---|---|
| 1 / 1 | Press House | [P230318](https://pastvu.com/p/230318). The vehicle and figures match in three other publications. |
| 2 / 2 and 3 / 3 | Mill and Bakery No. 2 | [P236115](https://pastvu.com/p/236115) and [P236111](https://pastvu.com/p/236111) show two separate buildings on the Roslavl road. |
| 4 / 4 and 5 / 5 | Brickworks No. 4 on MOPR Street and the municipal works on Krasninskoye Highway | Two different descriptions. [GASO Р-1459](https://gaso-smolensk.ru/f-r-1459-upravlenie-smolenskimi-kirpichnymi-zavodami-1-2-3-zapadnogo-oblastnogo-gosudarstvennogo-tresta-stroitelnyh-materialov-mineralnogo-proishozhdenija-zapsilikattrest-g-smolensk-1923-1930/) covers works 1–3. Neither entry has a secure publication match. |
| 6 / 6 | Timber mill | [P352026](https://pastvu.com/p/352026). Compare the chimney and stack of timber below the windows. |
| 7 / 8 | Municipal furniture factory on MOPR Street | No match. [GASO Р-2824](https://gaso-smolensk.ru/f-r-2824-smolenskaja-mebelnaja-fabrika-upravlenija-mebelnoj-i-bumazhnoj-promyshlennosti-moskovskogo-sovnarhoza-g-smolensk-1950-hhhh/) dates the beginning of the factory in that collection to November 1950. We cannot use its site for the prewar photograph. |
| 8 / 10 | Kalinin machine shop | Three online copies of [one mapped view](../kalinin/workshop.md). No verified PastVu match. |
| 9 / 11 | Distillery | [P299305](https://pastvu.com/p/299305). Compare the bare trees against the upper floors. |
| 10 / 12 | Tire repair workshops | [OK](https://ok.ru/smolenskgu/album/55144877391896/881855302680), [EtoRetro 34](https://etoretro.ru/pic74695.htm) and [Andcvet 37](https://andcvet.narod.ru/USSR/06/asd37.html) repeat one view. The catalog gives Kiev Highway. [GASO Р-3453](https://gaso-smolensk.ru/f-r-3453-smolenskij-shinoremontnyj-zavod-smolenskogo-oblastnogo-avtomobilnogo-upravlenija-g-smolensk-1935-1941-1943-hhhh/) dates the opening to 1935. The listed files start in 1943. We lack a site along the road. |
| 11 / 13 | Dairy | [P351714](https://pastvu.com/p/351714). The exterior staircase and vehicles coincide. |
| 12 / 16 | Smolensk Hotel | Both explicitly name a design. Excluded. |
| 13 / 17 | Pumping station | [P235057](https://pastvu.com/p/235057). Same foreground pile. The position is tentative. |
| 14 / 18 | Domennaya water tower | [P787120](https://pastvu.com/p/787120) links to [the second entry](https://goskatalog.ru/portal/#/collections?id=6609429). The first entry has a similar title. |
| 15 / 19 | Bathhouse | [P351716](https://pastvu.com/p/351716). The tree, pedestrians and façade match. |

The next pair, [16](https://goskatalog.ru/portal/#/collections?id=6609217) and [20](https://goskatalog.ru/portal/#/collections?id=6609939), gives a square and a street respectively. The [OK caption](https://ok.ru/smolenskgu/album/55144877391896/881589718552) names the square. A [local history of the district](https://drygoi-smolensk.ru/history/po-peterburgskomu-predmestyu_10143/) traces the name change from Sennaya. The atlas marks Zadneprovskaya Square as the probable site of [P1653583](https://pastvu.com/p/1653583). The pump island and camera remain uncertain.

Beyond the first block, [72](https://goskatalog.ru/portal/#/collections?id=6609377) and [93](https://goskatalog.ru/portal/#/collections?id=6609200) give the veterinary supply warehouses on Roslavl Highway. Three publications match one another. The collection history of [GASO Р-1451](https://gaso-smolensk.ru/f-r-1451-otkrytoe-akcionernoe-obshhestvo-smolzoovetsnab-g-smolensk-pos-tihvinka-1934-1941-1943-17-08-2015/) gives a much later address in Tikhvinka. The site in the 1930s is open.

## Repeat the comparison

```sh
python3 tools/catalog.py --album 12862/8
python3 tools/catalog.py --album "Механический цех"
python3 base/methods/construction/reprints.py
```

The last command needs NumPy. [comparisons.csv](comparisons.csv) contains 144 comparisons to 70 PastVu cards and six to three OK posts. For EtoRetro use the one-based `position` within the linked gallery. Each row compares online publications. The topic code alone is no proof that an online copy comes from the museum object.

We checked the sets side by side and recorded 2,391 corresponding points in [ties.csv](ties.csv). The origin is at the upper left after scaling to 405 pixels wide. Use the respective height in each row. We enhanced local contrast, used SIFT with a nearest-neighbor distance ratio below 0.84 and screened with a projective fit (USAC MAGSAC, 3 pixels). The area column is the fraction of the reference covered by the convex hull of retained features. From these we kept at most 16 separated points per comparison, at least 38 pixels apart in both views.

[The script](reprints.py) predicts each point from the others using both affine and projective transforms. The median of the 150 median prediction errors was 0.27 pixels with an affine transform and 0.30 with a projective transform. The highest projective median was 0.81. These errors describe the selected points. They do not measure the probability of a mistaken match, and other copies outside these collections can still exist.
