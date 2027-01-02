import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {parse} from 'csv-parse/sync'
import {readFrames,asAerial,aerialId,areaCodes} from '../src/aerial.js'
import {viewerPrints} from '../src/album-model.js'
import {unpack} from '../src/model.js'

const rows=parse(readFileSync(new URL('../../base/methods/smolensk-collection/aerial.csv',import.meta.url)),{columns:true})
const collection=areaCodes.map(id=>({id}))
const json=name=>JSON.parse(readFileSync(new URL('../dist/'+name,import.meta.url)))
const atlas=json(json('version.json').assets.atlas)

test('Each aerial crop has a checked ground area around its own center',()=>{
  const frames=readFrames(rows,collection)
  assert.deepEqual(frames,atlas.frames)
  assert.deepEqual(frames.map(f=>f.id),areaCodes)
  assert.equal(new Set(frames.map(f=>f.center.join(','))).size,4)
  assert.throws(()=>readFrames(rows,collection.slice(1)),/reference/)
  assert.throws(()=>readFrames(rows.slice(1),collection),/Missing/)
  assert.throws(()=>readFrames([...rows,rows[0]],collection),/reference/)
  const replace=changes=>readFrames([{...rows[0],...changes},...rows.slice(1)],collection)
  assert.throws(()=>replace({tl_lat:'32.05'}),/outside/)
  assert.throws(()=>replace({center_lat:'54.819'}),/corner order/)
  assert.throws(()=>replace({tr_lat:rows[0].bl_lat,tr_lon:rows[0].bl_lon}),/corner order/)
})

test('All four archive links select the requested scan and reuse one atlas record',()=>{
  const group=atlas.records.filter(r=>r[0]===aerialId)
  assert.equal(group.length,1)
  const p=unpack(group[0]), original=structuredClone(p)
  assert.equal(asAerial(p,atlas.frames,aerialId).area.id,areaCodes[0])
  for(const area of atlas.frames){
    assert.equal(atlas.alternate[area.id],aerialId)
    const view=asAerial(p,atlas.frames,area.id)
    assert.equal(view.id,aerialId)
    assert.equal(view.deg,null)
    assert.deepEqual([view.lat,view.lon],area.center)
    assert.equal(new URL(view.url).searchParams.get('id'),area.id)
    assert.ok(view.picture[0].endsWith('/'+area.id+'.jpg'))
    const prints=viewerPrints(view)
    assert.equal(prints.length,4)
    assert.equal(prints[0].id,area.id)
    assert.deepEqual(new Set(prints.map(v=>v.id)),new Set(areaCodes))
  }
  assert.deepEqual(p,original)
  const other=unpack(atlas.records.find(r=>r[0]!==aerialId))
  assert.equal(asAerial(other,atlas.frames,areaCodes[0]),other)
})
