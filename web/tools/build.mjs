// Only indexed metadata lives in the map bundle. Separate services host approved scans.
import {groupArchive,archiveChoices,collectionPicture} from './archive.mjs'
import {groupAlbum,albumPicture,printChoices} from './album.mjs'
import { readFile, mkdir, writeFile, copyFile, readdir } from 'node:fs/promises'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { createHash } from 'node:crypto'
import { parse } from 'csv-parse/sync'
import { build } from 'esbuild'
import { books } from '../src/model.js'
import {aerialId,readFrames} from '../src/aerial.js'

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
const sheets = '../base/methods/smolensk-collection/'
const byPoint=by(av,'id')
const amlRows=await csv(base+'methods/aml-1941/album')
const archiveRows=await csv(sheets+'items')
const archiveIndex=groupArchive(archiveRows,await csv(sheets+'sections'),await csv(sheets+'prints'),byPoint,amlRows,await csv(sheets+'placements'),await csv(sheets+'panels'))
const aml=groupAlbum(amlRows,byPoint,await csv(base+'methods/aml-1941/prints'),archiveRows)
const entries = by(await csv('../dist/records'), 'id')
const pv = by(await csv('data/pastvu'), 'cid')
const allPv = by(await csv(base + 'pastvu'), 'cid')
const alt = by(await csv(base + 'photos'), 'id')
const pictures = by(await csv('data/references'), 'url')
const rgakfd = by(await csv(base + 'rgakfd-index'), 'url')
const museum = by(await csv(base + 'museum-index'), 'url')
const places = by(await csv('data/places'),'id')
const descriptions = by(await csv(base + 'documented'),'catalog_id')
function accession(row) {
  if (!row) return ''
  if (row.series==='XII' && !row.inventory_code.includes('XII-'+row.item)) throw new Error('Review St Petersburg inventory '+row.catalog_id)
  return [row.inventory,row.inventory_code].filter(Boolean).join(' · ')
}
function museumCredit(row){
  if (!row) return ''
  // The text field also names the person who sent the prints.
  if (row.series==='21425') return row.author_original.includes('Фото А.Поссе.')?'А. Поссе':''
  if (row.series==='20809' && row.author_original.includes('Поссе Д.')) return 'Д. Поссе (по описи)'
  return row.author_original
}
function provenance(row){
  if (!row) return ''
  if (row.series==='21425') return 'Подборку дореволюционных видов Смоленска прислал В. И. Щеголев.'
  if (row.series==='9938') return 'Поступило от В. К. Ефременкова 19 сентября 1952 года.'
  if (row.series==='20809' && row.item!=='11') return 'Поступило от Т. М. Гирш 3 марта 1976 года.'
  return ''
}
function checkedLinks(raw){
  const out=[]
  for(const s of new Set((raw||'').split(' ').filter(Boolean))) {
    const url=new URL(safeLink(s))
    if(url.protocol!=='https:' || /(^|\.)old-smolensk\.ru$/i.test(url.hostname)) continue
    const site=url.hostname.replace(/^www\./,'')
    const names={'pastvu.com':'PastVu','openstreetmap.org':'OpenStreetMap','photo.rgakfd.ru':'РГАКФД',
      'gaso-smolensk.ru':'ГАСО','gaso.admin-smolensk.ru':'ГАСО','goskatalog.ru':'Госкаталог',
      'smoladmin.ru':'Администрация Смоленска','smolensk-museum.ru':'Смоленский музей-заповедник',
      'sobory.ru':'Соборы.ру','muttp.ru':'Трамвайно-троллейбусное предприятие','culture.ru':'Культура.РФ','arheologija.ru':'Археология','github.com':'Материалы исследования',
      'docs.historyrussia.org':'ЭБИД','smolgazeta.ru':'Смоленская газета','audiovis.nac.gov.pl':'NAC','commons.wikimedia.org':'Викисклад',
      'ok.ru':'Одноклассники','web.archive.org':'Интернет-архив','vk.com':'ВКонтакте'}
    const id=site==='docs.historyrussia.org'?url.pathname.split('/')[3]:site==='goskatalog.ru'?url.hash.match(/id=(\d+)/)?.[1]:
      ['pastvu.com','openstreetmap.org','photo.rgakfd.ru'].includes(site)?url.pathname.split('/').filter(Boolean).pop():''
    out.push([(names[site]||site)+(id?' · '+id:''),s])
  }
  return out
}
const archives = by(await csv(base + 'archival-scenes'),'id')
const press = new Map()
const comparisons=await csv(base+'overlap')
const reprints=new Map()
const collectionLabels={
  '1957':'Смоленск · издание 1957 года',aif:'АиФ Смоленск',aiftram:'АиФ · Смоленский трамвай',
  aml:'Подборка Амелина',and110:'Смоленск · and110',andcvet:'Смоленск · andcvet',
  batashov:'Карта Баташова · исходный снимок может быть недоступен',bookmuseum:'Смоленский музей-заповедник',
  bridgeman:'Bridgeman Images',city1900:'Архив городского сайта',city1940:'Архив городского сайта',
  collectibles:'MA-Shops',commons:'Викисклад',commons_other:'Викисклад',eparchy:'Смоленская епархия',
  etoretro:'ЭтоРетро',exhibition:'Туристер · выставка',g_aniso:'ГАНИСО',gaso:'ГАСО · архивная версия',
  gaso_pdf:'ГАСО',gdesign:'Администрация Смоленска',humus_extra:'Живой журнал · humus',
  humus_history:'Живой журнал · humus',karta:'Архив KARTA',krepost:'Смоленская крепость',
  leaf:'Фрагмент публикации',local_museum:'Смоленский музей-заповедник',menshagin:'Б. Г. Меньшагин',
  muar:'Музей архитектуры им. А. В. Щусева',museumdigital:'museum-digital Deutschland',ok:'Одноклассники',
  panels:'Подборка Амелина · фрагмент',pokryshkin:'Смоленская крепость',railwayz:'Railwayz',
  rgakfd:'РГАКФД',rkka:'Архив сайта РККА',smolbattle:'СмолБаттл',smolbattle_more:'СмолБаттл',
  sobory:'Соборы.ру',stoletiya:'АиФ Смоленск',strips:'РГАКФД · фрагмент',swiat:'Мазовецкая цифровая библиотека',
  transphoto:'ТрансФото',udar:'Форвита',upper_dnieper:'Историческая библиотека',waralbum:'Военный альбом',weitze:'Weitze'
}
for(const t of comparisons){
  // A direct source credit in the City Duma record does not confirm the same exposure.
  if(t.check!=='reviewed' || t.external_id==='C117976285')continue
  const key='P'+t.pastvu.split('/').pop()
  const items=reprints.get(key)||[]
  const title=collectionLabels[t.collection]
  if(!title || !t.url.startsWith('https://') || /^(?:https?:\/\/)(?:www\.)?old-smolensk\.ru/i.test(t.url))
    throw new Error('Review reprint '+t.external_id)
  const code=t.external_id
  const part=location(t.locator).replace(/\s*\/$/,'').replace(/^panel /,'Фрагмент ').replace(/ · xref .+$/,'')
  const label=part && !code.includes(part) ? code+' · '+part : code
  items.push([code,title,safeLink(t.url),label])
  reprints.set(key,items)
}
const overlaps=new Set(comparisons.filter(x=>x.collection==='rp').map(x=>[x.pastvu,x.external_id,x.url].join('|')))
for(const item of await csv(base+'methods/reserve/press')){
  const {atlas_id:id,external_id:key,url}=item
  if(!overlaps.has(['https://pastvu.com/p/'+id.slice(1),key,url].join('|')) || press.has(id))
    throw new Error('Review newspaper match '+key)
  press.set(id,item)
}
const earlySurvey=base+'methods/shchusev-early/'
const surveyReview=[...await csv(earlySurvey+'review'), ...await csv(base+'methods/shchusev-restoration/review')]
const earlyLabels=by(surveyReview.filter(x=>x.label_ru),'map_id')
const earlyCredits=by(surveyReview.filter(x=>x.pastvu),'map_id')
const presentationAlbum=by(await csv(earlySurvey+'album'),'map_id')
const researchNotes=new Map(Object.entries({
  P499533:'https://goskatalog.ru/portal/#/collections?id=19056689 https://transphoto.org/photo/946813/',
  P1525433:'https://goskatalog.ru/portal/#/collections?id=29008530 https://pastvu.com/p/1485928 https://pastvu.com/p/410935 https://www.smolensk-museum.ru/novosti/muzeynaya_zhizn/k-30-letiyu-muzeya-kvartiry-a-t-tvardovskij-v-smolenske-onlajn-meropriyatie/',
  P783630:'https://goskatalog.ru/portal/#/collections?id=10993067 https://goskatalog.ru/portal/#/collections?id=19058123 https://goskatalog.ru/portal/#/collections?id=27168178',
  P1532759:'https://goskatalog.ru/portal/#/collections?id=29008487 https://goskatalog.ru/portal/#/collections?id=9536546 https://goskatalog.ru/portal/#/collections?id=29008527 https://goskatalog.ru/portal/#/collections?id=29008429',
  P785359:'https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/arhitektura/bashnya-nikolskie-vorota/',
  P783755:'https://muttp.ru/o-predpriyatii/istoriya-predpriyatiya/',
  P783754:'https://www.sobory.ru/article/?object=05782',
  P786316:'https://goskatalog.ru/portal/#/collections?id=9541537 https://goskatalog.ru/portal/#/collections?id=9541496',
  P1205665:'https://goskatalog.ru/portal/#/collections?id=25917782',
  P355066:'https://www.openstreetmap.org/node/10636707519 https://www.smoladmin.ru/o-smolenske/turizm/dostoprimechatelnosti/pamyatniki/pamyatnyj-znak-v-chest-osvoboditelej-smolenska-ot-nemecko-fashistskih-zahvatchikov/'
}))
const findingAid = base+'methods/shchusev-5755/'
const files = by(await csv(findingAid+'files'),'file')
const groups = new Map()
for(const row of await csv(findingAid+'leaves')) {
  if(!row.map_id)continue
  const f=files.get(row.file), a=archives.get(row.map_id)
  if(!f || a?.url!==f.url || row.url!==a.url || !a.locator.startsWith(f.shelfmark+' · ') || row.status!=='mapped')
    throw new Error('Review file/leaf link '+row.file+'/'+row.leaf)
  const info=groups.get(a.id) || [f.shelfmark,f.catalog_id,f.register_id,[]]
  if(row.leaf)info[3].push(+row.leaf)
  groups.set(a.id,info)
}
const berlin = new Map(), berlinNotes = by(await csv('data/karlshorst'),'berlin_id')
for (const item of await csv(base+'methods/karlshorst/register')) {
  if (!item.map_id)continue
  if (item.review!=='linked'||berlin.has(item.map_id)||!/^\d+$/.test(item.berlin_id)||
      !/^\d+(?:-\d+)?$/.test(item.inventory)||item.url!=='https://berlin.museum-digital.de/object/'+item.berlin_id||
      item.national_id && (item.national_url!=='https://nat.museum-digital.de/object/'+item.national_id.slice(1)||!/^K\d+$/.test(item.national_id)))
    throw new Error('Review museum link '+item.berlin_id)
  item.note=berlinNotes.get(item.berlin_id)?.note||''
  berlinNotes.delete(item.berlin_id)
  berlin.set(item.map_id,item)
}
if(berlinNotes.size)throw new Error('Unlinked museum note '+berlinNotes.keys().next().value)
// Match individual forum citations without exposing retired album links or shared keys.
const forumAlbums = {
  '8621080':'Сергей Амелин · альбом «Смоленск 1941–1945»',
  '8622201':'Сергей Амелин · альбом «Мосты в 1941–1945»',
  '8921601':'Сергей Амелин · альбом «Смоленск 1945–1970»',
  '8918083':'Смоленский форум · Igor K.',
  '8918101':'Смоленский форум · Igor K.',
  '8176476':'Смоленский форум · Natka'
}
const annotations = {
  album_item:'PastVu ссылается на отдельный снимок в этом альбоме.',
  album:'В источнике PastVu указан альбом целиком.',
  inline_pastvu:'Автор вставил в сообщение изображение с PastVu.',
  post_and_caption:'Дату и беседку подтверждает обсуждение фотографии.',
  post:'PastVu ссылается на подборку. Номер снимка ещё не установлен.'
}
const forumCitations = new Map()
for(const item of await csv(base+'methods/amelin-albums/citations')){
  const {post,cid,evidence,position} = item
  const key='P'+cid
  if(!Object.hasOwn(forumAlbums,post)||!Object.hasOwn(annotations,evidence)||
      item.forum_url!=='https://forum.smolensk.ws/viewtopic.php?p='+post+'#p'+post||
      item.pastvu_url!=='https://pastvu.com/p/'+cid||forumCitations.has(key)||
      (position && !/^[1-9]\d*$/.test(position)))
    throw new Error('Review forum citation '+key)
  forumCitations.set(key, item)
}
const reserveExhibitions=new Map([
  ['https://smolmuseum.tilda.ws/barchevski','https://static.tildacdn.pub'],
  ['https://the-main-defender-of-smolensk.tilda.ws/','https://static.tildacdn.info'],
  ['https://prosecutorsoffice.tilda.ws/','https://static.tildacdn.info']
])
const archiveViews = new Map()
for(const item of await csv('data/archival-displays')){
  const row=archives.get(item.id)
  const exhibit=new URL(safeLink(item.url))
  const sourceHost=reserveExhibitions.get(exhibit.origin+exhibit.pathname)
  const collection=sourceHost && !exhibit.search && /^#rec\d+$/.test(exhibit.hash)
  const museumCard=collection && /^GK\d+$/.test(item.id) && descriptions.has(item.id.slice(2))
  if(archiveViews.has(item.id)||(!museumCard&&row?.url!==item.url)) throw new Error('Review archive item '+item.id)
  for(const src of [item.view,item.thumb]){
    const target=new URL(safeLink(src))
    const forumPhoto = exhibit.origin==='https://forum.smolensk.ws' &&
      exhibit.pathname==='/viewtopic.php' && /^ARC-WS-\d+-\d+$/.test(item.id) &&
      /^\/get\/\d+\/\d+\.\d+\/0_[a-z\d]+_[a-z\d]+_XL\.jpg$/.test(target.pathname) &&
      !target.search && !target.hash
    const expected=collection?sourceHost:forumPhoto?'https://img-fotki.yandex.ru':exhibit.origin
    if(target.protocol!=='https:'||target.origin!==expected)
      throw new Error('Review archive display '+item.id)
  }
  archiveViews.set(item.id,{...item,credit:row?.source_original||'Смоленский музей-заповедник'})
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
// A museum credit is a route back to the source, not a second exposure.
// Other views, album-level mentions and guessed matches stay out of this join.
const objectsById = by([...museum.values()],'catalog_id')
const creditsBySource = new Map(), creditTargets = new Map()
const reason = {source:'В источниках PastVu',original:'Оригинал по описанию PastVu',reprint:'Репродукция по описанию PastVu',item:'В публикациях снимка',cross:'Другая публикация'}
function recordCredit(id,object,kind){
  if (!Object.hasOwn(reason,kind)) return
  const pro = objectsById.get(object)
  if (!/^[1-9][0-9]+$/.test(object)) throw new Error('Review credit '+object)
  const group=creditsBySource.get(id)||new Map()
  if (!group.has(object) || kind==='source') group.set(object,[object,pro?.register_id||'',accession(pro),reason[kind]])
  creditsBySource.set(id,group)
}
for (const row of await csv(base+'museum-citations'))
  recordCredit('P'+row.pastvu_id,row.catalog_id,row.relation)
for (const row of museum.values()){
  for(const id of row.catalog_ids.split(' ').filter(Boolean)) recordCredit(id,row.catalog_id,'item')
  for(const url of row.cited_by_pastvu.split(' ').filter(Boolean)) recordCredit('P'+url.split('/').pop(),row.catalog_id,'source')
}
for(const row of await csv(base+'museum-matches'))
  recordCredit('P'+row.pastvu_id,row.catalog_id,'cross')
function creditsFor(id,ids){
  const found=new Map()
  for (const key of ids) for(const [code,c] of creditsBySource.get(key)||[]){
    if(!found.has(code)||c[3]===reason.source) found.set(code,c)
    const targets=creditTargets.get(code)||new Set()
    targets.add(id)
    creditTargets.set(code,targets)
  }
  return [...found.values()]
}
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
  const obj = isDoc && !archive ? museum.get(r.url) : null
  const view = archive?.view || (obj && descriptions.get(obj.catalog_id)?.view)
  const survey=earlyLabels.get(r.id)
  if(survey){
    if(!isDoc || survey.catalog_id!==obj?.catalog_id)throw new Error('Review label '+r.id)
    earlyLabels.delete(r.id)
  }
  const sourceCard=earlyCredits.get(r.id)
  const wartime=aml.groups.get(r.id)||[]
  const collection=archiveIndex.groups.get(r.id)||[]
  const archiveIds=collection.map(r=>r.id)
  const sign=record?.status==='placed'&&r.title==='Где это?'&&wartime.find(v=>v.relation==='comparison')
  const longerTitle=survey||sign?r.title:sourceCard?objectsById.get(sourceCard.catalog_id)?.title_original:''
  if(sourceCard){
    if(!longerTitle || !r.member_ids.split(' ').includes(sourceCard.pastvu))throw new Error('Review credit '+r.id)
    earlyCredits.delete(r.id)
  }
  const album=presentationAlbum.get(r.id)
  const review=researchNotes.get(r.id)
  const title = survey?.label_ru || sign?.title_original || r.title.replace(/^Фото из подборки "Фотографии с видом дореволюционного Смоленска\."\s*/i, '').replace(/^Фото\.\s*/i, '').trim()
  const origin = isPast ? 'p' : archive ? 'r' : isDoc ? 'm' : 'a'
  const cid = r.locator.slice(1)
  const ids = r.member_ids.split(' ')
  const item = isPast ? pv.get(cid) : isDoc ? archiveViews.get(r.id) : pictures.get(r.url) || pub.map(p=>pictures.get(p[1])).find(Boolean) || matches.get(r.id)
  const source = isPast ? 'PastVu' : archive ? archive.source_original : isDoc ? 'Госкаталог' : other?.source_original || r.source
  if (isPast && (!item || !/^(?:[a-z0-9]\/){3}[a-z0-9]+\.(?:png|jpe?g)$/i.test(item.file)))
    throw new Error('Missing file key for '+r.id)
  const choices=printChoices(wartime)
  const localScans=archiveChoices(collection)
  // These two KARTA pages and forum attachments expose thumbnail-sized files.
  // Prefer an independently indexed print, keeping both citations.
  const previewOnly=item?.credit==='SmolBattle'||['F140143','F140204'].includes(r.id)
  const scanFromAlbum = !item || previewOnly ? albumPicture(choices)||collectionPicture(localScans) : null
  const allScans=[...choices,...localScans]
  const variants=allScans.length>(scanFromAlbum?1:0)?allScans:[]
  const photoLink = scanFromAlbum || (!item ? null : isPast ? item.file : [safeLink(item.view),safeLink(item.thumb),safeLink(item.url),item.license||'',item.license_url ? safeLink(item.license_url) : '',item.credit||''])
  const arch = item && rgakfd.get(item.url)
  const bk=berlin.get(r.id)
  if (bk)berlin.delete(r.id)
  const author = item?.author || arch?.author_original || museumCredit(obj) ||
    (bk?.author==='Albert Dieckmann'?'Альберт Дикман':bk?'Михаил Савин':'')
  const placed = isPast && record?.status === 'placed' ? record : null
  const local=places.get(r.id)
  if(review && !local?.note)throw new Error('Missing comparison '+r.id)
  if(review)researchNotes.delete(r.id)
  if(local){
    const caption = forumCitations.get(r.id)?.evidence === 'post_and_caption'
    if(!(placed||isDoc||review||press.has(r.id)||caption) || !local.note ||
       (placed && !local.place) || (press.has(r.id) && local.place))
      throw new Error('Review local note '+r.id)
    places.delete(r.id)
  }
  const place = local?.place || (archive ? archive.place_original : isDoc ? museum.get(r.url)?.place_original : other?.place_original || other?.place || placed?.place)
  const label = isPast ? '' : location(obj?accession(obj):r.locator)
  const scan = isDoc && scans.get(r.id)
  if (scan) {
    if (museum.get(r.url)?.catalog_id!==r.id.slice(2)) throw new Error('Unmatched museum item '+r.id)
    scans.delete(r.id)
  }
  let references = []
  const refs = isPast ? ids.filter(k=>k!==r.id) : [...(secondary.get(r.id)||[])]
  const editions = isPast ? [...new Set(ids.flatMap(i=>[...(editionMap.get(i)||[])]))] : []
  const credits = isDoc ? [] : creditsFor(r.id,[r.id,...refs])
  const inventory=groups.get(r.id)
  if(r.id.startsWith('ARC-MUAR-5755-') && !inventory)throw new Error('Missing file '+r.id)
  let search = longerTitle||provenance(obj)
  if(collection.length)search+=' Собрание Smolensk '+archiveIds.join(' ')
  if(wartime.length)search+=' Военный альбом Aml 10094095 Смоленский форум'
  if(album){
    if(!isPast || !ids.includes(album.pastvu) || album.year_reported!=='1888')
      throw new Error('Review presentation album '+r.id)
    references.push(['НЭБ · запись РНБ по ссылке PastVu',safeLink(album.source_url),album.pastvu])
    search+=' РНБ Подарочный альбом 1888 '+album.title_original
    presentationAlbum.delete(r.id)
  }
  if (isPast) {
    for (const id of ids) {
      if(forumCitations.has(id)){
        const {post,position,evidence,forum_url} = forumCitations.get(id)
        const caption=forumAlbums[post]
        const slot = position?' · фото № '+position:''
        search+=' '+caption+' сообщение '+post+(caption.includes('Амелин')?' Aml Смоленский форум':'')
        references.push([caption,safeLink(forum_url),post+slot+' · '+annotations[evidence]])
        forumCitations.delete(id)
      }
      if(press.has(id)){
        const print=press.get(id)
        press.delete(id)
        refs.push(print.external_id)
        search+=' Рабочий путь Смоленщина в объективе фотокоров '+print.label
        references.push(['Смоленский музей-заповедник · Рабочий путь',safeLink(print.url),'№ '+Number(print.external_id.slice(1))+' · '+print.label])
      }
      if(churchItems.has(id)){
        const [link,pos]=churchItems.get(id)
        references.push(['Альбом «Всесвятская церковь»',link,'Фото № '+pos])
        refs.push('O'+link.split('/').pop())
      }
      if(churchItems.has(id) || id==='P2602884')search+=' Церковь Всех Святых в Солдатской слободе'
      const info = allPv.get(id.slice(1))
      if (id !== r.locator && info) references.push(['PastVu',safeLink(info.url),id + ' · ' + info.title])
    }
    const names=new Set()
    for(const id of ids)for(const [code,name,url,label] of reprints.get(id)||[]){
      if(refs.includes(code))continue
      refs.push(code)
      names.add(name)
      references.push([name,url,label])
    }
    if(names.size)search+=' '+[...names].join(' ')
  } else {
    references = pub.filter(([s,u,l])=>u!==r.url || (l && l!==label))
  }
  if(bk){
    search+=' Музей Берлин-Карлсхорст Museum Berlin-Karlshorst '+bk.inventory+' '+bk.author+
      (bk.author==='Albert Dieckmann'?' Альберт Дикман Дикманн':' Михаил Савин')
    refs.push('BK'+bk.berlin_id)
    if(bk.national_id && bk.national_id!==r.id){
      refs.push(bk.national_id)
      references.push(['museum-digital Deutschland',safeLink(bk.national_url),bk.inventory])
    }
  }
  for(const alias of [...refs,...archiveIds]){
    const key=alias.toUpperCase()
    if(!/^[A-Z0-9._-]+$/.test(key)||Object.hasOwn(alternate,key)&&alternate[key]!==r.id)
      throw new Error('Review publication alias '+key)
    alternate[key]=r.id
    if(alias!==key)alternate[alias]=r.id
  }
  const extra=[scan||null,refs,editions,search,credits,inventory||null,
    bk?[bk.berlin_id,bk.inventory,bk.note]:null,album?.year_reported,wartime.map(v=>v.id),variants,archiveIds]
  while(extra.length && (!extra.at(-1) || !extra.at(-1).length))extra.pop()
  output.push([r.id,origin,title,+r.year_from,+r.year_to,round(r.lat),round(r.lon),
    r.azimuth === '' ? null : +r.azimuth, r.location_class || 'P',
    +r.radius_band_m || null, safeLink(r.url), source, label, author, place || '', photoLink,
    r.flags, r.direction === 'AERO' || other?.aerial === 'true' || view==='aerial' ? 'air' : other?.interior === 'true' || view==='interior' ? 'inside' : '', ...extra])
  if (references.length || other || isDoc || placed || bk || review || longerTitle)
    details[r.id] = [references, [local?.note || other?.evidence || placed?.evidence || (isDoc && record?.evidence),longerTitle?(sign?'Название на PastVu «':'Название в описи «')+longerTitle+'»':'',provenance(obj)].filter(Boolean).join(' '),
                    other?.dating || archive?.date_original || (isDoc && museum.get(r.url)?.date_original) || '',
                    ...(placed||isDoc||review ? [checkedLinks([review||record?.controls,survey?.sources].filter(Boolean).join(' '))] : [])]
}
if(earlyCredits.size || earlyLabels.size || presentationAlbum.size || researchNotes.size)throw new Error('Unlinked survey or album entry')
if(forumCitations.size)throw new Error('Unlinked forum citation '+forumCitations.keys().next().value)
if(press.size)throw new Error('Unlinked newspaper record')
for(const [code,targets] of creditTargets){
  if(targets.size===1&&!checked.has('GK'+code)&&!Object.hasOwn(alternate,'GK'+code))alternate['GK'+code]=[...targets][0]
}
for(const {id} of av)if(Object.hasOwn(alternate,id.toUpperCase()))throw new Error('Alias shadows photo '+id)
if(berlin.size)throw new Error('Unlinked Berlin item '+berlin.keys().next().value)
if(places.size)throw new Error('Unknown local note '+places.keys().next().value)
if (scans.size) throw new Error('Unmapped museum references '+[...scans.keys()].slice(0,5))
const summary = {groups:output.length, photos:output.filter(p=>p[15]).length,
  additions:output.filter(p=>p[1]==='a').length, museum:output.filter(p=>p[1]==='m').length,
  archive:output.filter(p=>p[1]==='r').length, pastvu:output.filter(p=>p[1]==='p').length, bearings:output.filter(p=>p[7]!==null).length}
const frames=readFrames(await csv(sheets+'aerial'),archiveIndex.groups.get(aerialId)||[])
const atlas = JSON.stringify({summary,records:output,alternate,frames})
const notes = JSON.stringify(details)
if (/AF1Qip|googleusercontent|data:image|okcdn\.ru|[?&](?:access_token|key|token)=/i.test(atlas+notes)) throw new Error('Review private locators')

const sha = s => createHash('sha256').update(s).digest('hex').slice(0,12)
const assets = {}
async function asset(key, value) {
  const name = key + '-' + sha(value) + '.json'
  await writeFile('dist/'+name,value)
  assets[key] = name
}
await asset('album',aml.json)
await asset('archive',archiveIndex.json)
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
const template=await utf('src/album.html')
const galleryBundles=[]
let pages=''
for(const key of ['album','archive']){
  const archive=key==='archive'
  const result=await build({entryPoints:['src/album.js'],target:['es2020'],bundle:true,format:'esm',
    write:false,minify:true,define:{__ALBUM__:JSON.stringify(assets[key]),__ARCHIVE__:String(archive)}})
  const code=result.outputFiles[0].contents
  const name=key+'-'+sha(code)+'.js'
  galleryBundles.push(name)
  await writeFile('dist/'+name,code)
  const gallery=template.replace('__APP__',name).replace('__CSS__',cssName).replace('__ALBUM__',assets[key])
    .replace(/<!-- (album|archive) -->([\s\S]*?)<!-- end -->/g,(_,section,content)=>section===key?content:'')
    .replace('href="'+key+'.html"','aria-current="page" href="'+key+'.html"')
  await writeFile('dist/'+key+'.html',gallery)
  pages+=gallery
}
const release=sha(html+pages)
await writeFile('dist/version.json',JSON.stringify({release,...summary,assets})+'\n')
// Remove only obsolete bundles emitted by this build tool.
for (const f of await readdir('dist')) {
  if (/^(?:app|style|atlas|album|archive|details|city|houses)-[a-f0-9]{12}\.(js|css|json)$/.test(f) &&
      ![...Object.values(assets),appName,cssName,...galleryBundles].includes(f))
    await (await import('node:fs/promises')).unlink('dist/'+f)
}
console.log({release,...summary})
