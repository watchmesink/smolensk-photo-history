import test from 'node:test'
import {parse} from 'csv-parse/sync'
import assert from 'node:assert/strict'
import {readFileSync,readdirSync} from 'node:fs'
import {initial,unpack,filter,distribution,encodeState,decodeState,date,linkTo,nearby,direction,count} from '../src/model.js'
import {groupPoints} from '../src/group.js'
import {panel,smallCard,preview} from '../src/cards.js'
const read=name=>JSON.parse(readFileSync('dist/'+name))
const version=read('version.json')
const data=read(version.assets.atlas),notes=read(version.assets.details)
const rows=data.records.map(unpack),points=new Map(rows.map(p=>[p.id,p]))
const byQuery=q=>filter(rows,{...initial(),q})
test('Every group is available and within the period and city bounds',()=>{
  assert.equal(points.size,rows.length)
  assert.equal(data.summary.groups,rows.length)
  assert.equal(rows.length,parse(readFileSync('../dist/atlas.csv','utf8'),{columns:true}).length)
  for(const p of rows){
    assert.ok(p.from>=1850&&p.from<=p.to&&p.to<=1979,p.id)
    assert.ok(p.lat>54.718&&p.lat<54.844&&p.lon>31.803&&p.lon<32.161,p.id)
    assert.match(p.url,/^https?:\/\//)
    if(p.grade==='C')assert.ok(p.deg===null&&p.radius===null,p.id)
  }
})
test('The site reflects validated contributor reports and independently located PastVu cards',()=>{
  const all=parse(readFileSync('../dist/records.csv','utf8'),{columns:true})
  for(const entry of all.filter(e=>e.status==='placed'||e.status==='documented'||e.status==='additional')){
    const p=points.get(entry.group_id)
    assert.ok(p,entry.id)
    if(entry.status==='placed' && p.id!==entry.id)continue
    assert.ok(p.place,entry.id)
    assert.ok(notes[p.id]?.[1],entry.id)
  }
})
test('A direct source reference is available for every mapped PastVu group, with no external file in the release',()=>{
  for(const p of rows){
    if(p.origin==='p'){
      assert.match(linkTo(p,'thumb'),/^https:\/\/img\.pastvu\.com\/h\//)
      assert.match(linkTo(p),/^https:\/\/img\.pastvu\.com\/d\//)
      assert.match(linkTo(p,'full'),/^https:\/\/img\.pastvu\.com\/a\//)
    }
    if(p.picture){
      for(const size of ['thumb','view','full']){
        const u=new URL(linkTo(p,size))
        assert.ok(['img.pastvu.com','upload.wikimedia.org','photo.rgakfd.ru','smolbattle.ru','img-fotki.yandex.ru','sobory.ru','sgus.ru','www.smolensk-museum.ru','railwayz.info','www.freundeskreis-hagen-smolensk.de','www.foto.karta.org.pl','waralbum.ru','www.frontmedal.com','transphoto.org','archive-n.admin-smolensk.ru','static.tildacdn.pub','static.tildacdn.info','smolensk-aml-production.up.railway.app','smolensk-archive-production.up.railway.app'].includes(u.hostname))
      }
    }
  }
  assert.equal(data.summary.photos,rows.filter(p=>p.picture).length)
  assert.equal(readdirSync('dist').filter(f=>/\.(jpe?g|png|pdf|zip|webp|gif|sqlite|tiff?)$/i.test(f)).length,0)
  assert.doesNotMatch(JSON.stringify([data,notes]),/AF1Qip|(?:[?&])(?:key|api_key|token)=|\/Users\/|okcdn\.|googleusercontent/i)
})
test('Separate exposures published on one page retain their own display references',()=>{
  const a=points.get('SP034'),b=points.get('SP031')
  assert.equal(a.url,b.url)
  assert.ok(linkTo(a).endsWith('012_1.jpg'))
  assert.ok(linkTo(b))
  assert.notEqual(linkTo(a),linkTo(b))
  assert.match(linkTo(points.get('S541301')), /\/541301-/)
  assert.match(linkTo(points.get('H010')), /7_1552304555\.jpg/)
  const church=points.get('SBY296169')
  assert.match(linkTo(church,'thumb'), /05779_20160905_001239t\.jpg$/)
  assert.match(linkTo(church,'view'), /05779_20160905_001239\.jpg$/)
  assert.equal(linkTo(church,'view'),linkTo(church,'full'))
  for(const p of rows.filter(p=>linkTo(p).startsWith('https://sobory.ru/pic/'))){
    assert.notEqual(linkTo(p,'thumb'),linkTo(p,'full'))
    assert.equal(linkTo(p,'thumb'),linkTo(p,'full').replace(/\.jpg$/,'t.jpg'))
  }
  assert.match(linkTo(points.get('RWZ26855')), /1331287785\.jpg/)
  assert.match(linkTo(points.get('RWZ26857')), /1331288130\.jpg/)
  assert.equal(notes.RWZ26855[0].some(ref=>ref[2].includes('1049')),true)
  assert.equal(notes.RWZ26857[0].some(ref=>ref[2].includes('1050')),true)
  const csp=readFileSync('dist/index.html','utf8').match(/img-src [^;]+/)[0].split(' ')
  for(const p of rows.filter(p=>p.picture)){
    for (const kind of ['view','thumb','full']) assert.ok(csp.includes(new URL(linkTo(p,kind)).origin),p.id)
  }
})
test('RGAKFD links each full-screen view to its own catalog preview',()=>{
  const seen=new Set()
  for(const p of rows.filter(p=>linkTo(p).startsWith('https://photo.rgakfd.ru/'))){
    const small=new URL(linkTo(p,'thumb')),large=new URL(linkTo(p,'full'))
    assert.equal(small.searchParams.get('size'),'2')
    assert.equal(large.searchParams.get('size'),'3')
    assert.equal(p.picture[2],'https://photo.rgakfd.ru/photo/'+large.searchParams.get('objectId'))
    for(const k of ['objectId','attributeId','serial'])
      assert.equal(large.searchParams.get(k),small.searchParams.get(k))
    assert.equal(linkTo(p,'view'),large.href)
    seen.add(large.href)
  }
  assert.ok(seen.size>=140)
  assert.match(linkTo(points.get('R960024')), /ext=JPG&size=3/)
  assert.match(linkTo(points.get('R264570')), /ext=jpg&size=3/)
})
test('Sites based on descriptions remain distinct from additions',()=>{
  const counts=['a','p','m','r'].map(source=>filter(rows,{...initial(),source}).length)
  assert.deepEqual(counts,[data.summary.additions,data.summary.pastvu,data.summary.museum,data.summary.archive])
  assert.equal(counts.reduce((x,y)=>x+y),data.summary.groups)
  const p=points.get('GK9645089')
  assert.match(p.place,/Карпилова/)
  assert.equal(p.grade,'C')
  assert.equal(p.origin,'m')
})
test('Gagarin cards use separate museum descriptions and retain both issue years',()=>{
  const series=byQuery('ММГ К-3416')
  assert.equal(series.length,7)
  assert.ok(series.every(p=>p.origin==='m'&&p.grade==='C'&&p.deg===null))
  assert.equal(new Set(series.map(p=>p.title)).size,7)
  assert.equal(points.get('GK15754959').title,'Центральная сберегательная касса')
  assert.equal(points.get('GK15755011').from,1959)
  assert.equal(series.filter(p=>p.from===1958).length,6)
  assert.equal(points.has('GK15755000'),false)
  for(const id of ['22845705','22845010','9313931'])assert.equal(points.has('GK'+id),false)
})
test('St Petersburg inventory and Smolensk prints lead to their own map groups',()=>{
  const first=points.get('GK22021987')
  assert.deepEqual(byQuery('XII–2070').map(p=>p.id),[first.id])
  assert.equal(first.from,1869)
  assert.ok(byQuery('ГМИ СПб 192510').includes(first))
  assert.ok(byQuery('ГМИ СПб Инв.№-XII-2071 ф').includes(points.get('P1078114')))
  const cabs=points.get('P1102868')
  for (const q of ['СОМ 20362/3','XII/2079','ГМИ СПб 192519','11217855'])
    assert.ok(byQuery(q).includes(cabs),q)
  assert.equal(byQuery('XII-207').length,0)
  assert.match(panel(first,rows,notes[first.id]),/q=XII/)
  assert.match(panel(points.get('GK15755011'),rows,notes.GK15755011),/Открыть серию · ММГ К-3416/)
  assert.ok(!points.get('GK6611524').scan)
  assert.equal(points.get('GK20597329').deg,15)
  assert.equal(points.get('GK11218141').deg,285)
  assert.equal(points.get('GK22021984').deg,115)
  assert.equal(points.has('GK22021895'),false)
})
test('Two archival items share a gallery page but keep separate pictures and site pins',()=>{
  const selected=filter(rows,{...initial(),source:'r'})
  const first=points.get('ARC-GANISO-IND01'), second=points.get('ARC-GANISO-IND02')
  assert.ok(selected.includes(first) && selected.includes(second))
  assert.equal(first.url,second.url)
  assert.notEqual(first.locator,second.locator)
  assert.notEqual(first.lat,second.lat)
  assert.match(linkTo(first),/\/1_1758192799\.jpg$/)
  assert.match(linkTo(second),/\/2_1758192794\.jpg$/)
  assert.ok(byQuery('ГАНИСО').includes(second))
  assert.equal(decodeState('?source=r').f.source,'r')
  for(const p of selected){
    if(p.grade==='C')assert.equal(p.deg,null)
    else assert.ok(p.radius>0)
    assert.match(panel(p,rows,notes[p.id]),/По архивной подписи/)
  }
})
test('Keep the sender out of the photographer credit and preserve the original date and likely sites',()=>{
  const series = byQuery('СОМ 21425').filter(p=>p.origin==='m')
  assert.equal(series.length,30)
  assert.ok(series.every(p=>!p.author.includes('Щеголев') && !p.title.includes('Фото из подборки')))
  assert.equal(series.filter(p=>p.author==='А. Поссе').length,2)
  assert.ok(byQuery('Щеголев').includes(points.get('GK6611167')))
  assert.ok(byQuery('Ефременков').includes(points.get('GK12534122')))
  assert.equal(points.get('GK6611338').author,'Д. Поссе (по описи)')
  assert.equal(points.get('GK6611517').kind,'inside')
  assert.equal(points.get('GK6611167').deg,68)
  assert.equal(points.get('GK6611620').deg,null)
  assert.match(notes.GK6611167[1],/Щеголев/)
  assert.match(notes.GK6611167[2],/XIX/)
  assert.ok(notes.GK6611620[3].some(([,url])=>url.endsWith('825178')))
  assert.equal(points.has('GK6611661'),false)
})
test('Find a museum print by its independent inventory, object or register number without a second marker',()=>{
  const series=byQuery('СОМ 21425')
  assert.equal(series.length,40)
  assert.equal(series.filter(p=>p.origin==='p').length,9)
  assert.equal(new Set(series.map(p=>p.id)).size,40)
  for(const q of ['СОМ 21425/41','12534260','12410454','GK12534260']){
    assert.deepEqual(byQuery(q).map(p=>p.id),['P232726'],q)
  }
  assert.ok(byQuery('21425').includes(points.get('P232726')))
  assert.equal(data.alternate.GK12534260,'P232726')
  assert.equal(data.alternate.P354109,'P232726')
  assert.deepEqual(byQuery('СОМ 21425/5').map(p=>p.id),['O5382341170712'])
  assert.deepEqual(byQuery('СОМ 21425/31').map(p=>p.id),['P167699'])
  assert.equal(byQuery('СОМ 21425/17').length,0)
  assert.match(panel(points.get('P232726'),rows,notes.P232726),/collections\?id=12534260/)
  assert.match(panel(points.get('P232726'),rows,notes.P232726),/Открыть серию/)
})
test('Museum requests are opt-in. The catalog ID, registration and image number differ',()=>{
  const refs=parse(readFileSync('data/museum.csv','utf8'),{columns:true})
  const p=points.get('GK24827626')
  assert.deepEqual(p.scan,['24681978','27473452'])
  assert.ok(byQuery('24681978').includes(p))
  assert.ok(byQuery('24827626').includes(p))
  const indexed=rows.filter(q=>q.scan)
  assert.equal(indexed.length,refs.length)
  for(const q of indexed) {
    assert.equal(q.origin,'m')
    if(q.picture){
      assert.doesNotMatch(preview(q)+smallCard(q)+preview(q,true),/muzfo-imaginator/)
      assert.match(panel(q,rows,notes[q.id]),/Фото · Смоленский музей-заповедник/)
      continue
    }
    assert.equal(linkTo(q),'')
    assert.doesNotMatch(preview(q)+smallCard(q),/<img|muzfo-imaginator/)
    assert.match(preview(q),/data-open/)
    const large=preview(q,true)
    assert.ok(large.includes('src="https://goskatalog.ru/muzfo-imaginator/rest/images/original/'+q.scan[1]+'"'))
    assert.ok(large.includes('href="'+q.url+'"'))
    assert.ok(large.includes('referrerpolicy="no-referrer"'))
  }
})
test('The Reserve links two State Catalog cards to specific exhibition blocks and keeps site pins separate',()=>{
  for(const [id,block,path] of [['GK6610265','2024741391','14947_296'],['GK6611063','2027315171','14947-213'],['ARC-SGMZ-BAR19','2028477821','651']]){
    const q=points.get(id)
    assert.equal(q.picture[2],'https://smolmuseum.tilda.ws/barchevski#rec'+block)
    assert.equal(new URL(linkTo(q)).origin,'https://static.tildacdn.pub')
    assert.ok(linkTo(q).includes(path))
    assert.equal(q.origin,id.startsWith('GK')?'m':'r')
    assert.equal(q.grade,'C')
  }
  const visits=[1,2,3].map(n=>points.get('ARC-SGMZ-LUK0'+n))
  assert.deepEqual(visits.map(v=>v.from),[1968,1966,1968])
  assert.equal(new Set(visits.map(v=>linkTo(v))).size,3)
  assert.ok(visits.every(v=>v.kind==='inside' && v.grade==='C'))
  assert.match(notes['ARC-SGMZ-LUK04'][1],/1968.*1969/)
  const infirmary=points.get('ARC-SGMZ-TEN05')
  assert.ok(infirmary.lat>points.get('ARC-SGMZ-BAR19').lat)
  assert.equal(infirmary.from,1914)
  assert.equal(infirmary.to,1915)
  assert.match(linkTo(infirmary),/5-tenisheva-v-lazarete/)
  assert.match(linkTo(points.get('ARC-SGMZ-TV04')),/4-voennye-korespondenty/)
})
test('Newspaper matches link to existing photographs and preserve conflicting dates',()=>{
  const printed=byQuery('Смоленщина в объективе фотокоров')
  assert.equal(printed.filter(p=>p.origin==='p').length,3)
  for(const id of ['ARC-SGMZ-RP30','ARC-SGMZ-RP31','ARC-SGMZ-RP34']) assert.ok(printed.includes(points.get(id)))
  for(const [code,id] of [['Z001','P230318'],['Z005','P595897'],['Z007','P595902']]){
    assert.equal(data.alternate[code],id)
    assert.ok(printed.includes(points.get(id)))
    assert.ok(notes[id][0].some(([,url])=>url.endsWith('/news_1812/')))
  }
  assert.equal(points.get('P595897').from,1968)
  assert.match(notes.P595897[1],/1954.*1968/)
})
test('A zero bearing points north. The unknown bearing never enters the directional layer',()=>{
  const list=filter(rows,{...initial(),onlyDir:true})
  assert.equal(list.length,data.summary.bearings)
  assert.equal(direction(list.find(p=>p.deg===0)),'север')
  assert.equal(direction(points.get('P1102867')),'северо-восток')
  assert.ok(!list.includes(points.get('C96147107')))
})
test('Dates are inclusive, and the histogram does not multiply long exposure intervals',()=>{
  const p=points.get('P1102867')
  for(const value of [1868,1869,1870])assert.equal(filter([p],{...initial(),start:value,end:value}).length,1)
  assert.equal(filter([p],{...initial(),start:1871}).length,0)
  assert.equal(date(p),'1868–1870')
  const sum=distribution(rows).reduce((a,b)=>a+b,0)
  assert.ok(Math.abs(sum-rows.length)<.001)
})
test('Search handles the historic square, house, author, year, accession and card numbers',()=>{
  assert.ok(byQuery('площадь Победы').some(p=>p.title.includes('Смирнова')))
  assert.ok(byQuery('Карпилова').some(p=>p.id==='GK9645089'))
  assert.ok(byQuery('СМЗ КП 38050/20').some(p=>p.id==='GK9645089'))
  assert.ok(byQuery('1942').length>300)
  assert.equal(byQuery('1592317')[0].id,'P1592317')
  assert.equal(byQuery('p1102867')[0].id,'P1102867')
  assert.ok(byQuery('Прокудин-Горский').length>0)
  assert.equal(byQuery('unspecified-character-sequence-no-exposure').length,0)
  assert.ok(byQuery('Тенишевой').some(p=>p.id==='R42174'))
})
test('Every visible record belongs to exactly one group at each map scale',()=>{
  for(const z of [11,14,17,20]){
    const groups=groupPoints(rows,p=>({x:p.lon*2**z,y:p.lat*2**z*1.72}),40)
    const ids=groups.flatMap(g=>g.items.map(p=>p.id))
    assert.equal(new Set(ids).size,rows.length)
    assert.equal(ids.length,rows.length)
    assert.ok(groups.every(g=>g.items.length>0&&Number.isFinite(g.x+g.y)))
  }
})
test('Share links round-trip coordinates, periods, filters and Cyrillic',()=>{
  const f={...initial(),source:'a',q:'Крепость & башни',onlyImage:true,onlyDir:true,start:1901,end:1945}
  const map=[54.789846,32.065041,17]
  assert.deepEqual(decodeState(encodeState(f,'P170827','map',map)),{f,id:'P170827',view:'map',center:map})
  assert.deepEqual(decodeState('?map=NaN,0,1').center,null)
  assert.equal(decodeState('?from=2001&to=1911').f.start,1979)
})
test('Selected-source text is escaped and fallback links are usable',()=>{
  const row=points.get('A0003')
  assert.match(panel(row,[row],notes[row.id],null),/Открыть источник/)
  const bad={...row,title:'<script>bad</script>',author:'<img onerror=alert(0)>'}
  assert.doesNotMatch(panel(bad,[bad],null,null)+smallCard(bad),/<script|<img onerror/i)
  assert.match(linkTo(row),/\/original\/A0003\.jpg$/)
  const missing={...row,picture:null}
  assert.equal(linkTo(missing),'')
  assert.match(preview(missing),/Открыть источник/)
  assert.equal(count(21),'21 снимок')
  assert.equal(count(11),'11 снимков')
  assert.equal(count(24),'24 снимка')
})
test('Nearby groups are ordered by distance without excluding a shared camera position',()=>{
  const f=points.get('P1102867'),copy={...f,id:'other'}
  const close=nearby([...rows,copy],f,20)
  assert.ok(close.some(([p,m])=>m===0 && p===copy))
  assert.ok(!close.some(([p])=>p===f))
  assert.ok(close.every(([,m],i)=>i===0||m>=close[i-1][1]))
})
test('Every replacement identifies a canonical group, including P1336306',()=>{
  assert.equal(data.alternate.P1336306,'P263786')
  for(const id of Object.values(data.alternate))assert.ok(points.has(id),id)
})

test('Book filters use source credits, deduplicate prints and retain the whole date range',()=>{
  const index=parse(readFileSync('../base/book-index.csv','utf8'),{columns:true})
  const cited=new Map()
  for (const {book,pastvu} of index){
    const id='P'+pastvu.split('/').pop()
    const p=points.get(data.alternate[id]||id)
    if(!p)continue
    if(!cited.has(book))cited.set(book,new Set())
    cited.get(book).add(p.id)
  }
  assert.equal(cited.size,8)
  for(const [book,ids] of cited){
    const f=decodeState('?source=a&book='+book).f
    assert.deepEqual(new Set(filter(rows,f).map(p=>p.id)),ids,book)
    assert.equal(f.source,'p')
    assert.deepEqual(decodeState(encodeState(f,null,'map')).f,f)
  }
  assert.equal(decodeState('?book=constructor').f.book,'')
  const occupation=filter(rows,decodeState('?book=occupation').f)
  assert.ok(occupation.length>=122)
  const prewar=points.get('P945309')
  assert.ok(occupation.includes(prewar))
  assert.ok(byQuery('Амелин').includes(prewar))
  assert.ok(!filter(rows,decodeState('?book=occupation&from=1941&to=1945').f).includes(prewar))
  assert.match(panel(prewar,[],notes[prewar.id]),/Смоленск в оккупации/)
})
test('Publication codes, alternate album numbers and church spellings lead to the same entry',()=>{
  for (const [q,k] of [['W319303','O861986731289'],['O916905395224','P502401'],['O916861401880','P250126'],['P1336306','P263786']]){
    assert.equal(data.alternate[q],k)
    assert.equal(byQuery(q.toLowerCase())[0].id,k)
  }
  assert.ok(byQuery('916861401880').includes(points.get('P250126')))
  assert.ok(byQuery('ИС 20-113').includes(points.get('O861986731289')))
  assert.ok(byQuery('Всесвятская').includes(points.get('P2602884')))
  assert.ok(byQuery('Всехсвятская').includes(points.get('P502401')))
  assert.ok(byQuery('Всех Святых').includes(points.get('O916874711320')))
  assert.ok(notes.P250126[0].some(([,url])=>url.endsWith('916861401880')))
  assert.equal(byQuery('ARC-EBS-49565')[0].id,'ARC-EBS-49565')
})

test('Survey pins retain their evidence in Russian and keep comparison links separate from reprints',()=>{
  const hospital=points.get('P2102347')
  assert.equal(hospital.origin,'p')
  assert.equal(hospital.grade,'C')
  assert.match(hospital.place,/Красного Креста/)
  assert.equal(hospital.deg,null)
  const house=points.get('P1914606')
  assert.equal(house.grade,'C')
  assert.match(house.place,/Тюремный переулок/)
  assert.match(notes[house.id][1],/Офицерское собрание/)
  assert.ok(notes[house.id][3].some(([,url])=>url==='https://pastvu.com/p/1914605'))
  assert.match(panel(house,[],notes[house.id]),/Сверка места/)
  const flood=points.get('ARC-SGMZ-PAR07')
  assert.deepEqual([flood.grade,flood.radius,flood.deg],['B',50,45])
  assert.match(linkTo(flood),/1809\/big\/7_1647417826.jpg$/)
  for(const [, , , checks=[]] of Object.values(notes)){
    for(const [name,url] of checks){
      assert.ok(name.length>2)
      assert.equal(new URL(url).protocol,'https:')
    }
  }
})

test('Shchusev archive searches resolve files, their leaf numbers and multiple scenes per catalogue card',()=>{
  const collection=byQuery('ГНИМА ОФ-5755')
  assert.equal(collection.length,29)
  assert.ok(collection.every(p=>p.origin==='r' && !p.picture && !p.scan))
  for(const p of collection){
    assert.ok(byQuery(p.id).some(point=>point===p))
    for(const n of p.inventory[3]){
      const got=byQuery(p.inventory[0]+' л. '+n)
      assert.equal(got.length,1)
      assert.equal(got[0].id,p.id)
    }
  }
  for(const q of ['ГНИМА ОФ-5755/82','8825314','GK8825314','8710569'])assert.equal(byQuery(q).length,3)
  assert.equal(byQuery('ГНИМА ОФ-5755/79').length,4)
  assert.equal(byQuery('ГНИМА ОФ-5755/79 лист 3').length,0)
  assert.equal(byQuery('ГНИМА ОФ-5755/47 л. 92').length,0)
  assert.equal(byQuery('ГНИМА ОФ-5755/47 лист 76')[0].kind,'inside')
  const roof=byQuery('ГНИМА ОФ-5755/82 л. 2')[0]
  assert.deepEqual([roof.grade,roof.deg,roof.radius,date(roof)],['B',63,20,'Дело 1962'])
  const info=panel(roof,rows,notes[roof.id])
  assert.match(info,/Открыть серию · ГНИМА ОФ-5755/)
  assert.match(info,/Открыть дело · ГНИМА ОФ-5755\/82/)
  assert.match(info,/Дата относится к делу/)
  assert.equal(byQuery('ГНИМА ОФ-5755/82 л. 3')[0].deg,315)
  const excavation=points.get('ARC-SGMZ-PROT02')
  assert.match(linkTo(excavation),/382\/2-raskopki-sobora-na-prot\.jpg$/)
  assert.ok(notes[excavation.id][3].some(([,url])=>url.endsWith('pastvu.com/p/175765')))
})

test('Karlshorst sources stay with the photographed view and preserve conflicting captions',()=>{
  const results=byQuery('Берлин-Карлсхорст')
  assert.equal(results.length,22)
  assert.equal(results.filter(p=>p.origin==='p').length,18)
  assert.equal(results.filter(p=>p.origin==='a').length,4)
  assert.equal(byQuery('208427').length,16)
  assert.equal(byQuery('208427-151').length,0)
  for(const p of results){
    const [code,shelf]=p.berlin
    assert.ok(byQuery(shelf).includes(p))
    assert.ok(byQuery('BK'+code).includes(p))
    assert.equal(data.alternate['BK'+code],p.id)
    assert.ok(panel(p,[],notes[p.id]).includes('https://berlin.museum-digital.de/object/'+code))
  }
  assert.equal(data.alternate.K935272,'P792484')
  assert.equal(data.alternate.K1080756,'P1447599')
  assert.equal(byQuery('98082')[0].id,'P1447599')
  assert.equal(byQuery('201299')[0].id,'P2009125')
  assert.ok(byQuery('Альберт Дикман').includes(points.get('P1434089')))
  assert.ok(notes.P792484[0].some(([,url])=>url==='https://nat.museum-digital.de/object/935272'))
  assert.match(panel(points.get('P1440765'),[],notes.P1440765),/Орша/)
  assert.match(panel(points.get('P1440766'),[],notes.P1440766),/противоречат/)
  assert.match(panel(points.get('P792484'),[],notes.P792484),/зеркальны/)
})

test('Forum provenance distinguishes album items, source posts and quoted PastVu pictures',()=>{
  const cited=parse(readFileSync('../base/methods/amelin-albums/citations.csv','utf8'),{columns:true})
  const memberships=new Map()
  for(const item of cited){
    const id='P'+item.cid
    const ref=notes[id][0].find(x=>x[1]===item.forum_url)
    assert.ok(ref && ref[2].includes(item.post),id)
    const members=memberships.get(item.post)||[]
    members.push(id)
    memberships.set(item.post,members)
  }
  for(const [post,ids] of memberships){
    const hits=new Set(byQuery(post).map(x=>x.id))
    for(const id of ids)assert.ok(hits.has(id),id)
  }
  assert.ok(notes.P670572[0].some(x=>x[2].includes('альбом целиком')))
  assert.ok(notes.P411322[0].some(x=>x[0].includes('1945–1970')))
  assert.equal(points.get('P411322').from,1934)
  assert.ok(notes.P213107[0].some(x=>x[2].includes('вставил')))
  for(const key of ['ARC-WS-8176476-03','ARC-WS-8177139-01']){
    const entry=points.get(key)
    assert.equal(entry.origin,'r')
    assert.equal(new URL(linkTo(entry,'view')).hostname,'img-fotki.yandex.ru')
  }
  assert.ok(!points.get('ARC-WS-8175463-09').picture)
})

test('Reviewed reprints route to one group and retain their publication URLs',()=>{
  const readTable=name=>parse(readFileSync(name,'utf8'),{columns:true})
  const raw=new Map(readTable('../dist/records.csv').map(r=>[r.id,r.group_id]))
  const ids=new Map()
  for(const item of readTable('../base/overlap.csv')){
    const code=item.external_id, id=raw.get('P'+item.pastvu.split('/').pop())
    if(!id || item.check!=='reviewed' || code==='C117976285')continue
    if(ids.has(code))assert.equal(ids.get(code),id)
    ids.set(code,id)
    assert.equal(data.alternate[code],id,code)
    assert.ok(notes[id][0].some(([,url])=>url===item.url),code)
  }
  assert.ok(ids.size>=926)
  assert.ok(new Set(ids.values()).size>=480)
  assert.equal(data.alternate.C117976285,undefined)
  assert.equal(data.alternate.C115495832,'P233097')
  assert.equal(data.alternate.C17805914,'P341096')
  assert.equal(data.alternate.P396568,'P170824')
  assert.ok(points.has('P396564'))
  assert.ok(byQuery('87083372').includes(points.get('P1102868')))
  assert.ok(byQuery('A0951').includes(points.get('P2584869')))
  assert.ok(byQuery('ТрансФото').includes(points.get('P2692095')))
})
test('Keep redirect titles off the map and leave unresolved directions blank',()=>{
  const redirect=points.get('P1364113'), marker=points.get('P355066')
  assert.match(redirect.title,/Петра и Павла/)
  assert.equal(redirect.url,'https://pastvu.com/p/2526478')
  assert.ok(notes.P1364113[0].some(([,url])=>url==='https://pastvu.com/p/1364113'))
  assert.deepEqual([marker.from,marker.to,marker.deg],[1968,1973,null])
  assert.equal(marker.flags,'dates bearings')
  assert.equal(marker.url,'https://pastvu.com/p/1097309')
})

test('The Shchusev survey distinguishes scene names, credited prints and unplaced comparisons',()=>{
  const review=parse(readFileSync('../base/methods/shchusev-early/review.csv','utf8'),{columns:true})
  const catalog=new Map(parse(readFileSync('../base/museum-index.csv','utf8'),{columns:true}).map(r=>[r.catalog_id,r]))
  for(const entry of review){
    const raw=catalog.get(entry.catalog_id), q=byQuery(raw.inventory)
    if(!entry.map_id){
      assert.ok(!points.has('GK'+entry.catalog_id))
      continue
    }
    const p=points.get(entry.map_id)
    assert.ok(q.includes(p),entry.item)
    if(entry.label_ru) assert.equal(p.title,entry.label_ru)
    assert.ok(notes[p.id][1].includes(raw.title_original),entry.item)
  }
  assert.equal(byQuery('ГНИМА ОФ-5073/53')[0].deg,86)
  assert.equal(byQuery('ГНИМА ОФ-5073/32')[0].id,'P420553')
  assert.ok(notes.P783754[1].includes('Троицком'))
  assert.ok(notes.P786316[3].some(([,url])=>url.endsWith('9541537')))
})
test('The library album has 15 credited groups and no change of exposure year',()=>{
  const album=byQuery('РНБ 1888')
  assert.equal(album.length,15)
  for(const p of album){
    assert.equal(p.album,'1888')
    assert.ok(notes[p.id][0].some(([,url])=>url.endsWith('016316633/')))
    assert.match(panel(p,rows,notes[p.id]),/Подарочный альбом 1888 года/)
  }
  const gate=points.get('P785359')
  assert.ok(album.includes(gate))
  assert.deepEqual([gate.from,gate.to],[1871,1876])
  assert.match(notes[gate.id][1],/128 совпадениям/)
})

test('Architectural surveys link the individual negatives, camera notes and accession numbers',()=>{
  const review = parse(readFileSync('../base/methods/shchusev-restoration/review.csv','utf8'),{columns:true})
  const linked = review.filter(row=>row.map_id)
  assert.equal(new Set(linked.map(r=>r.map_id)).size,82)
  for(const row of linked){
    const p = points.get(row.map_id)
    assert.ok(p)
    assert.ok(byQuery('GK'+row.catalog_id).includes(p),row.item)
    if(row.status==='mapped'){
      assert.equal(p.title,row.label_ru)
      assert.ok(notes[p.id][1].includes('Название в описи'))
    }
  }
  for(const [query,id] of [
    ['XI-17053','P1532759'],['XI-17054','GK29008527'],['XI-17055','GK29008429'],
    ['XI-4942','P499533'],['ГНИМА НФ-ОФ-79/45','GK19056762'],['ГУОП-8623','GK27172279'],
    ['ИН-1444','GK25401433'],['Ф/ 5267','GK12534080']
  ])assert.deepEqual(byQuery(query).map(p=>p.id),[id])
  const s = byQuery('ГНИМА НФ-ОФ-875')
  assert.equal(s.length,13)
  assert.equal(s.filter(p=>p.picture).length,6)
  assert.equal(byQuery('Р XI-7166').length,4)
  for(const q of ['ГНИМА НФ-ОФ-875/12','XI-1705','ГУОП-862','Р XI-7166/3'])assert.equal(byQuery(q).length,0)
  assert.match(panel(points.get('P1532759'),rows,notes.P1532759),/Открыть серию · ГНИМА НФ-ОФ-875/)
  assert.match(panel(points.get('GK19056762'),rows,notes.GK19056762),/web\.archive\.org\/web\/20260412061339/)
  assert.match(notes.P1525433[1],/восточнее/)
  assert.equal(points.get('GK19056762').grade,'C')
  assert.equal(points.get('GK25401433').deg,108)
})
