import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {parse} from 'csv-parse/sync'
import {asset,indexAlbum,selected,referenceOnly,media,viewerPrints} from '../src/album-model.js'
import {filter,initial,unpack,linkTo} from '../src/model.js'

const read=f=>JSON.parse(readFileSync('dist/'+f))
const v=read('version.json')
const index=indexAlbum(read(v.assets.album))
const rows=read(v.assets.atlas).records.map(unpack)
const points=new Map(rows.map(r=>[r.id,r]))
const csv=parse(readFileSync('../base/methods/aml-1941/album.csv'),{columns:true})

test('All files remain browsable in source order. Frames stay under their original sheets',()=>{
  assert.equal(index.files.length,1548)
  assert.equal(index.files.filter(r=>r.available).length,1545)
  assert.equal(index.all.length,csv.length)
  assert.equal(new Set(index.all.map(p=>p.id)).size,csv.length)
  assert.deepEqual(index.files.map(r=>r.id),Array.from({length:1548},(_,i)=>'A'+String(i+1).padStart(4,'0')))
  assert.equal(selected(index,'frames').length,199)
  assert.equal(selected(index,'sheets').length,55)
  assert.equal(selected(index,'open').length+selected(index,'map').length,1548)
  for(const p of index.all){
    assert.equal(p.available,!!asset(p.id))
    assert.ok(p.title)
    if(p.file!==p.id)assert.ok(index.byId.get(p.file).children.includes(p))
    if(p.point)assert.ok(points.get(p.point).wartime.includes(p.id))
  }
})
test('Album search supports file numbers, panels, headings and PastVu IDs',()=>{
  for(const q of ['A0562','562','а0562','№ 562'])
    assert.deepEqual(selected(index,'all',q).map(p=>p.id),['A0562'])
  assert.deepEqual(selected(index,'all','UA0907a').map(p=>p.id),['UA0907a'])
  assert.ok(selected(index,'all','библиотек').length)
  assert.ok(selected(index,'all','P2102358').find(p=>p.id==='A0001'))
  assert.equal(index.byId.get('A0001').point,'P249169')
  assert.equal(index.byId.get('UA0907a').point,index.byId.get('UA0741a').point)
  assert.equal(index.byId.get('A0907').children.length,3)
  assert.ok(index.byId.get('A0907').mapped)
  assert.equal(index.byId.get('A0968').point,'')
})
test('Map and album link both ways. A related picture never replaces an existing PastVu image',()=>{
  const withAlbum=filter(rows,{...initial(),q:'Военный альбом Aml'})
  assert.deepEqual(new Set(withAlbum.map(p=>p.id)),new Set(index.all.map(p=>p.point).filter(Boolean)))
  for(const p of withAlbum){
    assert.ok(p.picture)
    if(p.origin==='p')assert.equal(new URL(linkTo(p)).hostname,'img.pastvu.com')
    for(const id of p.wartime)assert.equal(index.byId.get(id).point,p.id)
  }
  assert.equal(linkTo(points.get('A0562')),asset('A0562'))
  assert.equal(linkTo(points.get('A0562'),'thumb'),asset('A0562',true))
  assert.equal(linkTo(points.get('A0562'),'full'),asset('A0562'))
  assert.equal(index.byId.get('A1138').link,'related')
  for(const id of ['A1491','UA1281e']){
    const v=index.byId.get(id)
    assert.equal(v.link,'related')
    assert.equal(v.point,'P457133')
    assert.equal(points.get(v.point).origin,'p')
  }
  for(const id of ['A0398','A0399','A0402']){
    const p=points.get(index.byId.get(id).point)
    assert.equal(p.grade,'C')
    assert.equal(p.deg,null)
    assert.match(p.place,/Колхозной/)
  }
})
test('Published prints replace forum thumbnails, preserving the original citations',()=>{
  const details=read(v.assets.details)
  for(const [id,file] of [['A0050','A0050'],['A0867','A1017'],['S254419','A0992'],['S542324','A0666']]){
    const p=points.get(id)
    assert.equal(linkTo(p,'thumb'),asset(file,true))
    assert.equal(linkTo(p,'view'),asset(file))
    assert.equal(linkTo(p,'full'),asset(file))
    assert.equal(p.picture[5],'Альбом Aml')
    assert.ok([p.url,...details[id][0].map(r=>r[1])].some(url=>url.includes('smolbattle.ru/')))
  }
})
test('Other print links go both ways and distinguish crops, mirrors and separate views',()=>{
  const pairs=parse(readFileSync('../base/methods/aml-1941/prints.csv'),{columns:true})
  const linked=selected(index,'prints')
  assert.equal(linked.reduce((n,r)=>n+r.prints.length,0),2*pairs.length)
  for(const p of linked){
    assert.ok(p.available)
    let size=Infinity
    for(const [id,part,flip] of p.prints){
      const other=index.byId.get(id)
      assert.ok(other.available&&other.point===p.point)
      assert.ok(other.prints.some(([k,v,x])=>k===p.id&&v===-part&&x===flip))
      assert.ok(other.w*other.h<=size)
      size=other.w*other.h
    }
  }
  const rel=(a,b)=>index.byId.get(a).prints.find(([key])=>key===b)
  assert.deepEqual(rel('A0469','A0738'),['A0738',1,false])
  assert.deepEqual(rel('A0570','A0049'),['A0049',-1,false])
  assert.equal(rel('A0501','A0502')[2],true)
  assert.equal(rel('A0040','A0041'),undefined)
  assert.deepEqual(rel('A0369','UA1073a'),['UA1073a',0,false,true])
  assert.deepEqual(rel('UA1073a','UA1073b'),['UA1073b',0,false,true])
  assert.equal(index.byId.get('UA1073a').point,'A0369')
  assert.equal(index.byId.get('A0890').link,'related')
  assert.equal(index.byId.get('A0650').link,'related')
  assert.equal(index.byId.get('A0947').prints.length,4)
  assert.ok(index.byId.get('UA0047f').point)
  assert.deepEqual(selected(index,'prints','A1491').map(p=>p.id),['A1491'])
})
test('The map opens the wider print and offers details and negatives for the same exposure',()=>{
  let switches=0
  for(const p of rows){
    const choices=viewerPrints(p)
    if(!choices.length)continue
    const albumOptions=choices.filter(v=>index.byId.has(v.id))
    if(!albumOptions.length)continue
    switches++
    assert.ok(choices.length>1)
    assert.equal(p.origin,'a')
    assert.deepEqual(choices[0].picture,p.picture)
    for(const {id,picture} of albumOptions){
      const other=index.byId.get(id)
      assert.equal(other.link,'publication')
      assert.equal(other.point,p.id)
      assert.equal(asset(id),picture[0])
    }
  }
  assert.ok(switches>=50)
  for(const [id,wide,detail] of [['F140143','A1450','A1114'],['A1187','A1187','A1349'],['A1258','UA1270a','A1258']]){
    const prints=viewerPrints(points.get(id))
    assert.equal(prints[0].id,wide)
    assert.match(prints.find(o=>o.id===detail).text,/Деталь/)
  }
  assert.equal(linkTo(points.get('F140204')),asset('UA0316c'))
  assert.match(viewerPrints(points.get('A0369')).find(o=>o.id==='UA1073a').text,/Негатив/)
  assert.equal(viewerPrints(points.get('P457133')).length,0)
})
test('The bilingual market sign retains the original PastVu question and a tentative scene marker',()=>{
  const p=points.get('P921785')
  assert.equal(p.grade,'C')
  assert.equal(p.deg,null)
  assert.equal(p.origin,'p')
  assert.match(p.title,/Markt-Platz/)
  assert.match(p.place,/Базарная/)
  assert.match(read(v.assets.details)[p.id][1],/Где это\?/)
  assert.equal(index.byId.get('A0460').point,p.id)
  assert.equal(viewerPrints(p).length,0)
})
test('References without permission have no hosted media URL or payload, even in the preview grid',()=>{
  for(const id of [...referenceOnly,'invalid','../A0001','A0001?','A0001.jpg']){
    assert.equal(asset(id),'')
    assert.equal(asset(id,true),'')
  }
  for(const id of referenceOnly){
    assert.equal(index.byId.get(id).available,false)
    const row=csv.find(c=>c.id===id)
    assert.equal([row.sha256,row.thumb_sha256,row.width,row.height,row.size_bytes,row.crop].join(''),'')
  }
  assert.match(readFileSync('dist/album.html','utf8'),new RegExp(media))
  assert.doesNotMatch(JSON.stringify(index.all),/AF1Qip|googleusercontent|photos\.google\.com|[?&](?:access_token|key|token)=/i)
})
