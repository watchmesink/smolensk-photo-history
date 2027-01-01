// The site contains metadata only. Visitor browsers request individual files at their sources.
import { readFile, mkdir, writeFile, copyFile, readdir } from 'node:fs/promises'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { createHash } from 'node:crypto'
import { parse } from 'csv-parse/sync'
import { build } from 'esbuild'
import { books } from '../src/model.js'

const dir = path.dirname(fileURLToPath(import.meta.url))
process.chdir(path.join(dir, '..'))
const utf = name => readFile(name, 'utf8')
const csv = async name => parse(await utf(name + '.csv'), {columns: true, bom: true, skip_empty_lines: true})
const by = (rows, key) => new Map(rows.map(row => [row[key], row]))
const round = value => Math.round(Number(value) * 1e6)
const dirPath = 'dist'
await mkdir(dirPath, {recursive:true})

function safeLink(s) {
  const u = new URL(s)
  if (!['https:','http:'].includes(u.protocol) || u.username || u.password ||
      /(?:token|access_key|signature|(?:[?&])key=|AF1Qip|googleusercontent|photos\.google\.com|okcdn\.ru)/i.test(s))
    throw new Error('Review public URL on ' + u.hostname)
  return s
}

function location(v) {
  return v.replace(/\s*·?\s*(?:ID\s+)?AF1Qip[^\s]+/g,'')
    .replace(/^PDF page and illustration /,'Страница PDF и иллюстрация ')
    .replace(/^PDF page /,'Страница PDF ').replace(/ · part /g,' · фрагмент ')
    .replace(/ · page /g,' · стр. ').replace(/^File (\d+) · .+$/,'Файл № $1')
    .replace(/\s*·\s*$/,'').trim()
}

const base = '../base/'
const av = await csv('../dist/atlas')
const entries = by(await csv('../dist/records'), 'id')
const pv = by(await csv('data/pastvu'), 'cid')
const allPv = by(await csv(base + 'pastvu'), 'cid')
const alt = by(await csv(base + 'photos'), 'id')
const pictures = by(await csv('data/references'), 'url')
const rgakfd = by(await csv(base + 'rgakfd-index'), 'url')
const museum = by(await csv(base + 'museum-index'), 'url')
const places = by(await csv('data/places'),'id')
function checkedLinks(raw){
  const out=[]
  for(const s of new Set((raw||'').split(' ').filter(Boolean))) {
    const url=new URL(safeLink(s))
    if(url.protocol!=='https:' || /(^|\.)old-smolensk\.ru$/i.test(url.hostname)) continue
    const site=url.hostname.replace(/^www\./,'')
    const names={'pastvu.com':'PastVu','openstreetmap.org':'OpenStreetMap','photo.rgakfd.ru':'РГАКФД',
      'gaso-smolensk.ru':'ГАСО','gaso.admin-smolensk.ru':'ГАСО','goskatalog.ru':'Госкаталог',
      'smoladmin.ru':'Администрация Смоленска','smolensk-museum.ru':'Смоленский музей-заповедник',
      'ok.ru':'Одноклассники','web.archive.org':'Интернет-архив','vk.com':'ВКонтакте'}
    const id=site==='goskatalog.ru'?url.hash.match(/id=(\d+)/)?.[1]:
      ['pastvu.com','openstreetmap.org','photo.rgakfd.ru'].includes(site)?url.pathname.split('/').filter(Boolean).pop():''
    out.push([(names[site]||site)+(id?' · '+id:''),s])
  }
  return out
}
const archives = by(await csv(base + 'archival-scenes'),'id')
const archiveViews = new Map()
for(const item of await csv('data/archival-displays')){
  const row=archives.get(item.id)
  if(archiveViews.has(item.id)||!row||row.url!==item.url) throw new Error('Review archive item '+item.id)
  for(const src of [item.view,item.thumb]){
    const target=new URL(safeLink(src))
    if(target.protocol!=='https:'||target.hostname!==new URL(row.url).hostname)
      throw new Error('Review archive display '+item.id)
  }
  archiveViews.set(item.id,{...item,credit:row.source_original})
}
const scans = new Map(), imageIds = new Set()
for (const {catalog_id:id,register_id:reg,image_id:image} of await csv('data/museum')) {
  const row = museum.get('https://goskatalog.ru/portal/#/collections?id=' + id)
  if (![id,reg,image].every(v=>/^[1-9][0-9]+$/.test(v)) || row?.catalog_id!==id ||
      row.register_id!==reg || scans.has('GK'+id) || imageIds.has(image))
    throw new Error('Review museum reference ' + id)
  scans.set('GK'+id,[reg,image])
  imageIds.add(image)
}
// A single page can contain dozens of unrelated frames. Bind those displays to
// a verified publication ID and parent exposure, never just the album URL.
const displays=by(await csv('data/displays'), 'publication_id')
const matches=new Map()
const editionMap=new Map()
for(const record of await csv(base+'book-index')){
  if(!Object.hasOwn(books,record.book)) throw new Error('Review publication '+record.book)
  const id='P'+record.pastvu.split('/').pop()
  if(!allPv.has(id.slice(1))) throw new Error('Unknown PastVu book credit '+id)
  const s=editionMap.get(id)||new Set()
  s.add(record.book)
  editionMap.set(id,s)
}
const churchItems=new Map()
for(const row of await csv(base+'methods/soldatskaya/album')){
  if(row.status!=='PastVu'||row.position==='31')continue
  if(!row.inliers||+row.inliers<60)throw new Error('Review album position '+row.position)
  churchItems.set(row.reference_or_candidate, [safeLink(row.url),row.position])
}
const secondary=new Map()
const publications = new Map()
const alternate = {}
for (const p of await csv(base + 'publications')) {
  if(p.publication_id!==p.photo_id){
    const refs=secondary.get(p.photo_id)||[]
    refs.push(p.publication_id)
    secondary.set(p.photo_id,refs)
  }
  const items = publications.get(p.photo_id) || []
  items.push([p.source_original, safeLink(p.url), location(p.locator)])
  publications.set(p.photo_id,items)
  const asset=displays.get(p.publication_id)
  if (asset) {
    if (asset.photo_id!==p.photo_id || new URL(asset.view).hostname!==new URL(p.url).hostname ||
        new URL(asset.thumb).hostname!==new URL(p.url).hostname)
      throw new Error('Review publication '+p.publication_id)
    if (!matches.has(p.photo_id) || p.primary==='true') matches.set(p.photo_id,{...asset,url:p.url})
    displays.delete(p.publication_id)
  }
}

if (displays.size) throw new Error('Unknown publication '+displays.keys().next().value)
const output = [], details = {}
const checked = new Set()
for (const r of av) {
  if (checked.has(r.id) || !/^[a-z0-9_-]+$/i.test(r.id)) throw new Error('Review ID ' + r.id)
  checked.add(r.id)
  const isPast = r.origin === 'pastvu'
  const isDoc = r.origin === 'documented'
  const archive = isDoc && archives.get(r.id)
  if(isDoc && !archive && !museum.has(r.url))throw new Error('Unlinked description '+r.id)
  const record = entries.get(r.id)
  const other = alt.get(r.id) || (!isPast && !isDoc ? record : null)
  const pub = publications.get(r.id) || []
  const title = r.title.replace(/^Фото\.\s*/i, '').trim()
  const origin = isPast ? 'p' : archive ? 'r' : isDoc ? 'm' : 'a'
  const cid = r.locator.slice(1)
  const ids = r.member_ids.split(' ')
  const item = isPast ? pv.get(cid) : archive ? archiveViews.get(r.id) : pictures.get(r.url) || pub.map(p=>pictures.get(p[1])).find(Boolean) || matches.get(r.id)
  const source = isPast ? 'PastVu' : archive ? archive.source_original : isDoc ? 'Госкаталог' : other?.source_original || r.source
  if (isPast && (!item || !/^(?:[a-z0-9]\/){3}[a-z0-9]+\.(?:png|jpe?g)$/i.test(item.file)))
    throw new Error('Missing file key for '+r.id)
  const photoLink = !item ? null : isPast ? item.file : [safeLink(item.view),safeLink(item.thumb),safeLink(item.url),item.license||'',item.license_url ? safeLink(item.license_url) : '',item.credit||'']
  const arch = item && rgakfd.get(item.url)
  const author = item?.author || arch?.author_original || (isDoc && museum.get(r.url)?.author_original) || ''
  const placed = isPast && record?.status === 'placed' ? record : null
  const local=places.get(r.id)
  if(local){
    if(!(placed||isDoc)||!local.note||placed&&!local.place)throw new Error('Review local note '+r.id)
    places.delete(r.id)
  }
  const place = local?.place || (archive ? archive.place_original : isDoc ? museum.get(r.url)?.place_original : other?.place_original || other?.place || placed?.place)
  const label = isPast ? '' : location(r.locator)
  const scan = isDoc && scans.get(r.id)
  if (scan) {
    if (museum.get(r.url)?.catalog_id!==r.id.slice(2)) throw new Error('Unmatched museum item '+r.id)
    scans.delete(r.id)
  }
  let references = []
  const refs = isPast ? ids.filter(k=>k!==r.id) : [...(secondary.get(r.id)||[])]
  const editions = isPast ? [...new Set(ids.flatMap(i=>[...(editionMap.get(i)||[])]))] : []
  let search = ''
  if (isPast) {
    for (const id of ids) {
      if(churchItems.has(id)){
        const [link,pos]=churchItems.get(id)
        references.push(['Альбом «Всесвятская церковь»',link,'Фото № '+pos])
        refs.push('O'+link.split('/').pop())
      }
      if(churchItems.has(id) || id==='P2602884')search='Церковь Всех Святых в Солдатской слободе'
      const info = allPv.get(id.slice(1))
      if (id !== r.locator && info) references.push(['PastVu',safeLink(info.url),id + ' · ' + info.title])
    }
  } else {
    references = pub.filter(([s,u,l])=>u!==r.url || (l && l!==label))
  }
  for(const alias of refs){
    const key=alias.toUpperCase()
    if(!/^[A-Z0-9._-]+$/.test(key)||Object.hasOwn(alternate,key)&&alternate[key]!==r.id)
      throw new Error('Review publication alias '+key)
    alternate[key]=r.id
    if(alias!==key)alternate[alias]=r.id
  }
  output.push([r.id,origin,title,+r.year_from,+r.year_to,round(r.lat),round(r.lon),
    r.azimuth === '' ? null : +r.azimuth, r.location_class || 'P',
    +r.radius_band_m || null, safeLink(r.url), source, label, author, place || '', photoLink,
    r.flags, r.direction === 'AERO' || other?.aerial === 'true' ? 'air' : other?.interior === 'true' ? 'inside' : '', ...(refs.length||editions.length||search?[scan||null,refs,editions,search]:scan?[scan]:[])])
  if (references.length || other || isDoc || placed)
    details[r.id] = [references, local?.note || other?.evidence || placed?.evidence || (isDoc && record?.evidence) || '',
                    other?.dating || archive?.date_original || (isDoc && museum.get(r.url)?.date_original) || '',
                    ...(placed||isDoc ? [checkedLinks(record?.controls)] : [])]
}
for(const {id} of av)if(Object.hasOwn(alternate,id.toUpperCase()))throw new Error('Alias shadows photo '+id)
if(places.size)throw new Error('Unknown local note '+places.keys().next().value)
if (scans.size) throw new Error('Unmapped museum references '+[...scans.keys()].slice(0,5))
const summary = {groups:output.length, photos:output.filter(p=>p[15]).length,
  additions:output.filter(p=>p[1]==='a').length, museum:output.filter(p=>p[1]==='m').length,
  archive:output.filter(p=>p[1]==='r').length, pastvu:output.filter(p=>p[1]==='p').length, bearings:output.filter(p=>p[7]!==null).length}
const atlas = JSON.stringify({summary,records:output,alternate})
const notes = JSON.stringify(details)
if (/AF1Qip|googleusercontent|data:image|okcdn\.ru|[?&](?:access_token|key|token)=/i.test(atlas+notes)) throw new Error('Review private locators')

const sha = s => createHash('sha256').update(s).digest('hex').slice(0,12)
const assets = {}
async function asset(key, value) {
  const name = key + '-' + sha(value) + '.json'
  await writeFile('dist/'+name,value)
  assets[key] = name
}
await asset('atlas',atlas)
await asset('details',notes)
for (const k of ['city','houses']) await asset(k,await utf('data/'+k+'.json'))
const ids = Object.fromEntries([...checked].map(id=>[id,true]))
for (const id of ['P1102867','GK9645089','R42174','C96147107']) if (!ids[id]) throw new Error(id)
const leaflet = (await utf('node_modules/leaflet/dist/leaflet.css')).replace(/(?:background-image|behavior):\s*url\([^)]+\);/g,'')
const css = await build({stdin:{loader:'css',contents:leaflet+'\n'+await utf('src/style.css'),resolveDir:path.resolve('src')},
   minify:true,bundle:true,write:false,external:['./*.woff2']})
const cssName = 'style-'+sha(css.outputFiles[0].contents)+'.css'
await writeFile('dist/'+cssName,css.outputFiles[0].contents)
for(const font of ['golos-text','lora']) {
  for(const subset of ['cyrillic','latin']){
    const name=font+'-'+subset+'-wght-normal.woff2'
    await copyFile('node_modules/@fontsource-variable/'+font+'/files/'+name,'dist/'+name)
  }
}
let licenses=''
for (const name of ['leaflet','@fontsource-variable/golos-text','@fontsource-variable/lora'])
  licenses += name+'\n'+await utf('node_modules/'+name+'/LICENSE')+'\n\n'
await writeFile('dist/notices.txt',licenses)
const result = await build({entryPoints:['src/app.js'],target:['es2020'],bundle:true,format:'esm',
  write:false,minify:true,define:{__FILES__:JSON.stringify(assets)}})
const app = result.outputFiles[0].contents
const appName = 'app-'+sha(app)+'.js'
await writeFile('dist/'+appName,app)
const html = (await utf('src/index.html')).replace('__APP__',appName).replace('__CSS__',cssName)
   .replaceAll('__START__',assets.atlas).replaceAll('__MAP__',assets.city)
   .replaceAll('__HOUSES__',assets.houses)
await writeFile('dist/index.html',html)
await copyFile('src/emblem.svg','dist/emblem.svg')
const release = sha(html)
await writeFile('dist/version.json',JSON.stringify({release,...summary,assets})+'\n')
// Remove only obsolete bundles emitted by this build tool.
for (const f of await readdir('dist')) {
  if (/^(?:app|style|atlas|details|city|houses)-[a-f0-9]{12}\.(js|css|json)$/.test(f) &&
      ![...Object.values(assets),appName,cssName].includes(f))
    await (await import('node:fs/promises')).unlink('dist/'+f)
}
console.log({release,...summary})
