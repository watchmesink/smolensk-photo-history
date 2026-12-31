# M. G. Kaverznev in Smolensk, 13–17 September 1952

The [inventory](inventory.csv) covers all 89 Shchusev Museum prints in ГНИМА ОФ-5661/173–261. Search for Каверзнев М. Г. and Каверзнев Михаил Геронтиевич. The [PastVu crosswalk](pastvu.csv) records 32 photographer credits, including one without a State Catalog ID. To check the joins, run `python3 base/methods/kaverznev/check.py` from the repository root. Read the Russian source captions with `python3 tools/catalog.py --series 5661/173-261`.

| September | Prints | PastVu links to a catalog ID |
|---|---:|---:|
| 13 | 13 | 3 |
| 14 | 23 | 7 |
| 15 | 31 | 12 |
| 16 | 8 | 2 |
| 17 | 14 | 7 |
| Total | 89 | 31 |

The State Catalog export gives the day in `periodStr`. Its normalized year field loses the day. All 89 items share accession act 8 /пп от 11.02.2013 and specify black-and-white photographic printing on paper. The museum’s own item number in `extExhibitId` is preserved as `museum_system_id`. Each number identifies a collection object. Two positive prints can share a negative.

## What appears on the map

* Thirty cited items and one disputed citation point to existing PastVu records. A citation proves a source claim. Test the actual print when a title conflicts with the subject.
* Twelve descriptions get provisional markers under `origin=documented`. Seven mark the subject and five estimate a camera. The other 45 located prints remain in the comparison table. Item [179](https://goskatalog.ru/portal/#/collections?id=10459609) shows an embrasure without a named location.
* Every item has a comparison or an explanation for withholding it. The comparison column contains numeric PastVu IDs. The numeric part of each GK identifier opens a State Catalog card. The museum photographs have not been compared directly, so the survey adds zero to the confirmed count.

## Decisions a print comparison can resolve

**Wall by the river.** [PastVu 784271](https://pastvu.com/p/784271) credits [176](https://goskatalog.ru/portal/#/collections?id=10459656). Its arcade and pole line recede to the right. [175](https://goskatalog.ru/portal/#/collections?id=10459636) has a different sheet size. Entries 174–177 are landscape, 178 is portrait. A crop can account for either. [The wall](https://www.openstreetmap.org/way/98240624) runs about 150 m from the Dnieper Gate to [Volkov Tower](https://www.openstreetmap.org/way/98240614). The caption order reverses at 174. Compare the nearest arch and the pole crossing each crenellation before separating the prints. None gets an extra pin.

**St John the Theologian.** [197](https://pastvu.com/p/785358) and [199](https://pastvu.com/p/784253) have direct links. Their map positions are roughly 43 and 37 m from the [church centre](https://www.openstreetmap.org/way/237967462). Use 40 m as a representative distance for three other full views. The southeast pair was taken two days after the south and northeast views. [The north portal](https://goskatalog.ru/portal/#/collections?id=10459744), the vault and the dome each have two prints. Keep one subject pin per pair.

**Gorodyanka.** [229](https://goskatalog.ru/portal/#/collections?id=10459769) describes a wall inside the building. [PastVu 784257](https://pastvu.com/p/784257) credits that ID but names the west facade. Exposed arcading and an opening in the cropped reference warrant a comparison with 225–228. Leave the attribution unresolved.

**St Michael.** The [overhead photograph](https://pastvu.com/p/536318) credits Kaverznev on 15 September via an older virtual museum page. That page timed out. The PastVu card does not provide an inventory number. Hold 243 and 244 together. The [northern narthex](https://pastvu.com/p/784261) is a separate view. For the southeast estimate in 230 use a distance of 45 m, between the approaches in the [south](https://pastvu.com/p/784254) and [southwest](https://pastvu.com/p/784260) views.

**Trinity and St Abraham’s monasteries.** For 257 the [north wall](https://www.openstreetmap.org/way/237229784) runs 11.7 m east and 2.6 m north. Its inward normal points about 168°. Place the observer in the courtyard approximately 19 m from the centre, consistent with the [window view](https://pastvu.com/p/2668899). At St Abraham’s, [260](https://goskatalog.ru/portal/#/collections?id=10459842) and [261](https://goskatalog.ru/portal/#/collections?id=10459864) both specify the **north facade**. The 1770s date belongs to the south porch. [PastVu 784251](https://pastvu.com/p/784251) credits 260.

All five camera distances are estimates. Site offsets, date ranges, viewing sides and uncertainties are recorded in [documented.csv](../../documented.csv).
