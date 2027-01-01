# Interactive photo atlas

[Open Smolensk on Railway](https://smolensk-production.up.railway.app/) · [Wartime gallery](https://smolensk-production.up.railway.app/?view=gallery&from=1941&to=1945&photo=1) · [An example record](https://smolensk-production.up.railway.app/?id=P1102867)

The map and gallery share a single catalog and use Russian labels. The period is inclusive through December 1979. Select a year to include every record whose date range overlaps that year. The small histogram spreads one unit across each record's possible years and uses a logarithmic height scale. Totals for overlapping date filters must not be added together.

- Click a group to zoom in. A list opens for coincident viewpoints. Click a camera to see its direction, the source, other publications and nearby records. On a phone, expand the bottom card for details.
- A sector marks an approximate bearing clockwise from north. Its width is illustrative. A scene marker identifies a visible subject when the camera is unknown. A scene never receives a bearing. [More on location evidence](../base/README.md#combined-map).
- PastVu groups retain their source links. Independently placed cards, conflicting locations and uncertain dates have separate notes. The other layers distinguish additional exposures from museum and archival descriptions awaiting comparison. [Archive entries](https://smolensk-production.up.railway.app/?view=gallery&source=r) have their own filter.
- Select a publication under **Издание в источниках PastVu**. The eight choices come from the [book credit index](../base/book-index.csv). For example [Smolensk under Occupation](https://smolensk-production.up.railway.app/?book=occupation&view=gallery) includes prewar photographs cited in the book. Date filters use the photograph dates. Credit counts can differ from map totals when a citation belongs to an unplaced record or another print in the same group.
- Search a secondary publication ID such as [W319303](https://smolensk-production.up.railway.app/?id=W319303). The map opens its parent exposure. PastVu reprints in [the All Saints album](../base/methods/soldatskaya/) also link back to the corresponding album items. Similarity suggestions are kept separate.
- Open **О привязке** to see place comparisons for documented and independently located records. The links under **Сверка места** point to evidence for the location. They can show different photographs. [Russian site notes](data/places.csv) explain the working assumptions for independently placed PastVu entries.
- Find a museum print by its inventory number, register number or catalogue object ID. [СОМ 21425](https://smolensk-production.up.railway.app/?q=%D0%A1%D0%9E%D0%9C+21425&view=gallery) includes descriptions and photographs already linked to the museum. [Item 41](https://smolensk-production.up.railway.app/?id=GK12534260) opens its existing group. A museum link identifies a source. It does not create another exposure. The table keeps the museum’s entire author field, including the sender in the Shchegolev series. The site separates the sender from the named photographer.
- Look up an architectural survey by shelf mark, register number, object ID or individual leaf. Search [ГНИМА ОФ-5755/47 л. 76](https://smolensk-production.up.railway.app/?q=%D0%93%D0%9D%D0%98%D0%9C%D0%90%20%D0%9E%D0%A4-5755%2F47%20%D0%BB.%2076&view=gallery) for the church interior. The [file and leaf index](../base/methods/shchusev-5755/) also documents disputed dates and excluded reproductions. **Дело** marks the file date. A catalogue ID can lead to several groups.
- [Museum Berlin-Karlshorst](https://smolensk-production.up.railway.app/?q=%D0%91%D0%B5%D1%80%D0%BB%D0%B8%D0%BD-%D0%9A%D0%B0%D1%80%D0%BB%D1%81%D1%85%D0%BE%D1%80%D1%81%D1%82&view=gallery) has 22 linked photographs. Look up an inventory number such as `208427-142`, a Berlin code such as `BK98082` or the German national code `K1080756`. These lead to the same PastVu view. The [crosswalk and tests](../base/methods/karlshorst/) distinguish direct source credits, reflected reprints and independent location evidence.
- Use the share button to copy an individual link. The address bar also preserves map position, filters and search. Press `/` to search or use the arrow keys to step between photographs outside map focus. Press Escape to dismiss a dialog.

## Reproduce the release

Use Python 3, Node.js 22 or later and npm. From this folder, run the following.

```sh
npm ci
npm run check
npm start
```

Open [the local preview](http://127.0.0.1:4189/). The preview server binds only to localhost. The build runs [the validated catalog exporter](../tools/atlas.py), including accepted contribution reports, and writes hashed assets and a `version.json` manifest to `web/dist/`. It requires no network after package installation. `npm test` checks the current build. It never requests a photograph. A page opened by a visitor requests images from their hosting sites. For automated UI checks, intercept those requests in the browser **before** navigation and use a local placeholder or a failed response.

Only maintainers publish the static files. Review the files in `dist/`, confirm the intended Railway project, then run the following from `web/` with the maintainer's project ID. The production service is named `smolensk`.

```sh
railway up ./dist --path-as-root --no-gitignore --website --project "$PROJECT_ID" --environment production --service smolensk --ci
```

Compare [the public release manifest](https://smolensk-production.up.railway.app/version.json) with the local one. Verify the HTML, named assets, a deep link and the no-image fallback. There is no separate database, upload endpoint, server-side image proxy or photo storage on Railway. A Git commit alone does not publish the site.

## Data and credits

- The [catalog](../base/) supplies the observations and source URLs. The [source guide](../SOURCES.md) describes the collections. This project carries no blanket license for their photographs. Check the original record before reuse.
- [PastVu](https://pastvu.com/) file keys and optional photographer credits in [pastvu.csv](data/pastvu.csv) correspond to the public photo records by numeric ID. [references.csv](data/references.csv) joins public display URLs to the exact publication page. [displays.csv](data/displays.csv) identifies a specific publication and parent record for a photograph in a thread or album. The build can display a different publication of an already matched frame and retains both references. Keep credentials, temporary signed links, album access tokens and media out of the repository.
- The browser requests individual images from the hosts listed in the [content security policy](src/index.html) with the referrer suppressed. Sources include PastVu, Wikimedia Commons, the Russian State Film and Photo Archive, SmolBattle, Sobory.ru, the university sports museum, the Smolensk Museum Reserve, Railwayz, Freundeskreis Hagen–Smolensk, KARTA, War Album, Frontmedal, TransPhoto and GANISO. Hosting sites receive visitors' network requests. Direct references can expire. A failed image leaves the source link available. Albums and publications without a verified direct reference use the original record and a locator.
- [Archival display links](data/archival-displays.csv) identify each entry by both its atlas ID and its source page. A caption can identify a photograph on the [GANISO industry page](https://archive-n.admin-smolensk.ru/deyatelnost/vystavki/promyshlennost-smolenskoj/) even when several distinct views share the same URL. A display link never changes its comparison status.
- [Museum image references](data/museum.csv) use three separate identifiers. Join the object ID and register number to [the museum index](../base/museum-index.csv), then use the image ID in the record’s main public image URL or its only image URL from the [2021 catalog data](https://github.com/infoculture/goscatalogru/tree/b5098b2dabda9e5e81b63eed6ba8606294166e1e). One object can have several images. The map only requests an original from goskatalog.ru when a visitor asks to view it. Availability is unverified. Keep these out of the direct preview totals. The viewer offers the source page on failure.
- Modern street, land, river and building geometry © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The local vector extracts [city.json](data/city.json) and [houses.json](data/houses.json) are available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). They are independent of the historical catalog. The map uses no remote tile requests. For an optional refresh, install Python Requests and run `python3 tools/fetch_osm.py .cache/osm`, then `python3 tools/geography.py .cache/osm`. Reuse cached queries and respect the Overpass instance limits. The compiler stores delta-encoded Mercator coordinates. The renderer decodes them in the browser.
- Leaflet, Golos Text and Lora are bundled locally. Their license notices ship in [notices.txt](https://smolensk-production.up.railway.app/notices.txt).
