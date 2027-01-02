import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {parse} from 'csv-parse/sync'
import {archiveAsset,indexArchive,archiveSelected,archivePage,codePattern,panelPattern} from '../src/archive-model.js'
import {indexAlbum,viewerPrints} from '../src/album-model.js'
import {initial,unpack,filter,linkTo} from '../src/model.js'
import {groupArchive} from '../tools/archive.mjs'

const read=f=>JSON.parse(readFileSync('dist/'+f))
const csv=f=>parse(readFileSync('../base/methods/'+f+'.csv'),{columns:true})
const {assets}=read('version.json')
const index=indexArchive(read(assets.archive)),aml=indexAlbum(read(assets.album))
const atlas=read(assets.atlas)
const rows=atlas.records.map(unpack),points=new Map(rows.map(r=>[r.id,r]))

test('All image inventory entries are individually addressable. Shared bytes have one public path',()=>{
  const text=archiveSelected(index,'text')
  assert.equal(index.files.length,1026)
  assert.equal(Object.keys(index.sections).length,57)
  assert.equal(text.length,50)
  assert.equal(new Set(index.files.filter(r=>r.available).map(r=>r.filename)).size,945)
  assert.equal(archiveSelected(index,'bridges').length,293)
  assert.equal(archiveSelected(index,'city').length,39)
  assert.equal(archiveSelected(index,'tanks').length,694)
  assert.equal(archiveSelected(index,'all','','T18').length,98)
  assert.ok(archiveSelected(index,'all','','U04').every(p=>!p.point))
  assert.ok(archiveSelected(index,'open').every(p=>!p.mapped))
  assert.equal(archiveSelected(index,'all','B06-002')[0].point,'A1070')
  assert.equal(archiveSelected(index,'all','A1070')[0].id,'B06-002')
  assert.ok(archiveSelected(index,'all','Никольские ворота').length>=2)
  for(const p of text)assert.equal(archiveAsset(p.filename),'')
  for(const id of ['D00-009','D00-002','D00-025','T04-024','U08-014','U08-018','U08-012','T27-040']){
    assert.ok(text.some(p=>p.id===id))
  }
  assert.equal(archiveAsset('../full/A0001.jpg'),'')
  assert.equal(archiveAsset('B07-001.svg'),'')
  assert.match(archiveAsset(index.byId.get('T07-014').filename),/\.png$/)
  assert.equal(index.byId.get('B07-027').filename,'B00-010.jpg')
})
test('Scans with both sides keep their inscription and can link to the original exposure',()=>{
  const both=archiveSelected(index,'reverse')
  assert.equal(both.length,26)
  for(const id of ['B06-055','T04-008','T04-011','T16-009','T21-014','U08-002']){
    const r=both.find(v=>v.id===id)
    assert.ok(r.mapped&&r.available&&r.note)
    assert.ok(points.get(r.point).archiveIds.includes(id))
  }
  assert.equal(index.byId.get('T04-008').point,'A1434')
  assert.equal(index.byId.get('T04-011').point,'DST04011')
  assert.equal(index.byId.get('B06-079').point,'P432666')
  assert.equal(index.byId.get('T05-001').point,'A0944')
  assert.equal(index.byId.get('T05-006').point,'A0944')
  assert.ok(index.byId.get('B06-055').prints.some(([id])=>id==='B06-010'))
  assert.ok(!index.byId.get('T05-005').mapped)
})
test('Map, archive and Aml links agree in both directions. PastVu remains the default for its own photos',()=>{
  const linked=new Set(archiveSelected(index,'map').map(p=>p.point))
  const result=filter(rows,{...initial(),q:'Собрание Smolensk'})
  assert.deepEqual(new Set(result.map(p=>p.id)),linked)
  assert.ok(linked.size>=450)
  for(const p of index.files){
    if(p.aml)assert.ok(aml.byId.get(p.aml).archive.includes(p.id))
    if(p.mapped){
      const target=points.get(p.point)
      assert.ok(target.archiveIds.includes(p.id))
      assert.equal(atlas.alternate[p.id],p.point)
      if(target.origin==='p')assert.match(linkTo(target,'full'),/^https:\/\/img\.pastvu\.com\//)
    }else assert.ok(!atlas.alternate[p.id])
    for(const [id,crop] of p.prints){
      const other=index.byId.get(id)
      assert.equal(other.point,p.point)
      assert.ok(other.prints.some(([k,c])=>k===p.id&&c===-crop))
    }
  }
  assert.ok(!index.byId.get('T33-004').prints.some(([id])=>id==='T33-005'))
  const sequence=['T33-003','T33-004','T33-005'].map(id=>index.byId.get(id).point)
  assert.ok(sequence.every(Boolean))
  assert.equal(new Set(sequence).size,3)
  for(const p of rows){
    const choices=viewerPrints(p)
    if(!choices.length)continue
    assert.deepEqual(choices[0].picture,p.picture)
    for(const v of choices)if(v.id&&(codePattern.test(v.id)||panelPattern.test(v.id))){
      const r=index.byId.get(v.id)
      assert.equal(r.point,p.id)
      assert.equal(archiveAsset(r.filename),v.picture[0])
      assert.equal(archivePage(v.id),v.picture[2])
      assert.ok(['photo','reverse'].includes(r.kind))
    }
  }
  assert.deepEqual(filter(rows,{...initial(),q:'T18-006'}).map(r=>r.id),['P1539955'])
})
test('No provider access key, external photo, unsupported format or unverified link in the release',()=>{
  const data=csv('smolensk-collection/items'),folders=csv('smolensk-collection/sections')
  const copies=csv('smolensk-collection/prints'),album=csv('aml-1941/album')
  const av=new Map(parse(readFileSync('../base/atlas.csv'),{columns:true}).map(r=>[r.id,r]))
  const placements=csv('smolensk-collection/placements')
  const fragments=csv('smolensk-collection/panels')
  const build=(r,parts=fragments)=>groupArchive(r,folders,copies,av,album,placements,parts)
  assert.throws(()=>groupArchive(data,folders,copies,av,album,placements.slice(1),fragments))
  assert.deepEqual(JSON.parse(build(data).json),read(assets.archive))
  assert.throws(()=>build(data,fragments.slice(1)))
  assert.throws(()=>build(data,[...fragments,fragments[0]]))
  for(const override of [{parent:'T04-024'},{height:'99999'},{left:'-1'},{compare_to:'P0'},
                        {full:'full/../T00-001a.png'},{atlas_id:'P481021'},{relation:'match'}]){
    assert.throws(()=>build(data,[{...fragments[0],...override},...fragments.slice(1)]))
  }
  for(const override of [{reference:'B07-007'},{inliers:'2'},{residual:'4'}]){
    assert.throws(()=>build(data,fragments.map(r=>r.id==='T00-001a'?{...r,...override}:r)))
  }
  for(const diff of [{full:'https://example.org/a.jpg'},{small:'small/invalid.webp'},{comment:'?resourcekey=test'},
    {atlas_id:'missing'},{kind:'document'},{filename_original:'drive.google.com/path'}]){
    assert.throws(()=>build([{...data[0],...diff},...data.slice(1)]))
  }
  for(const page of ['archive','album']){
    const html=readFileSync('dist/'+page+'.html','utf8')
    assert.ok(html.includes('aria-current="page" href="'+page+'.html"'))
    assert.equal(html.match(/<title>/g).length,1)
    assert.doesNotMatch(html,/__ALBUM__|__APP__|__CSS__|<!-- (?:archive|album) -->|resourcekey|googleusercontent/i)
  }
})
test('New collection photographs use explicit comparisons and a stable source link',()=>{
  const placements=csv('smolensk-collection/placements')
  const ids=new Set()
  for(const s of placements){
    const r=index.byId.get(s.item_id),p=points.get(s.atlas_id)
    assert.equal(r.point,p.id)
    assert.equal(p.origin,'a')
    assert.ok(p.archiveIds.includes(r.id))
    if(r.kind==='restricted'){
      assert.ok(!r.available && !p.picture)
      assert.match(r.credit,/INTERFOTO/)
      assert.equal(archiveAsset(r.filename),'')
    }else{
      assert.ok(r.available)
      assert.ok(p.picture)
    }
    if(s.relation==='primary'){
      assert.ok(!ids.has(p.id))
      ids.add(p.id)
      assert.equal(p.url,'https://smolensk-production.up.railway.app/archive.html?id='+r.id)
    }
  }
  for(const r of placements)assert.ok(ids.has(r.atlas_id))
  for(const [id,point] of [['U08-012','DST27040'],['T27-040','DST27040'],
    ['U08-014','DSU08014'],['U08-018','DSU08014']]){
    assert.equal(index.byId.get(id).point,point)
    assert.ok(!index.byId.get(id).available)
  }
  assert.equal(index.byId.get('T18-001').point,'DST18001')
  assert.equal(index.byId.get('T18-036').point,'O918351323416')
  assert.equal(filter(rows,{...initial(),q:'T18-007'})[0]?.id,'DST18007')
  assert.equal(linkTo(points.get('DST18007'),'full'),archiveAsset('T18-007.jpg'))
})

test('The sheet viewer separates each printed view, alias, reference and comparison',()=>{
  const parts=archiveSelected(index,'panels')
  assert.equal(parts.length,40)
  assert.equal(archiveSelected(index,'sheets').length,15)
  assert.equal(new Set(parts.map(p=>p.file)).size,14)
  assert.equal(index.files.length+parts.length,index.byId.size)
  assert.equal(index.byId.get('T00-001').children.length,7)
  assert.deepEqual(index.byId.get('T27-056').children,index.byId.get('T27-016').children)
  assert.deepEqual(archiveSelected(index,'all','t00-001E').map(p=>p.id),['T00-001e'])
  assert.deepEqual(archiveSelected(index,'panels','','T00').length,14)
  assert.equal(archiveSelected(index,'all','T00-001').length,1)
  assert.equal(archiveAsset('T00-001h.png'),'')
  assert.equal(archiveAsset('T00-001a.jpg'),'')
  for(const p of parts){
    assert.ok(panelPattern.test(p.id))
    assert.ok(index.byId.get(p.file).children.includes(p))
    assert.equal(p.filename,p.id+'.png')
    assert.ok(archiveAsset(p.filename,true).endsWith('/small/'+p.id+'.webp'))
    if(!p.mapped){
      assert.ok(!atlas.alternate[p.id])
      if(p.compare)assert.ok(!points.get(p.compare).archiveIds.includes(p.id))
      continue
    }
    assert.equal(atlas.alternate[p.id],p.point)
    assert.ok(points.get(p.point).archiveIds.includes(p.id))
    if(p.reference)assert.equal(index.byId.get(p.reference).point,p.point)
    if(p.relation==='placement')assert.equal(linkTo(points.get(p.point),'full'),archiveAsset(p.filename))
  }
  assert.equal(index.byId.get('T27-016a').point,index.byId.get('T27-016b').point)
  assert.equal(index.byId.get('T19-016b').compare,'P481021')
  assert.equal(index.byId.get('T00-001b').point,'P261936')
  assert.equal(index.byId.get('T00-001e').point,'DST00001e')
  assert.equal(index.byId.get('T27-128b').point,'P1485758')
})
