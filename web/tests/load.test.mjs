import test from 'node:test'
import assert from 'node:assert/strict'
import {load} from '../src/load.js'

const asset='details-83f53e791a43.json'

test('Retry only the JSON file that belongs to this page, bypassing a stale missing response',async()=>{
  const calls=[], waits=[]
  const result=await load(asset,async(url,options)=>{
    calls.push([url,options?.cache])
    if(calls.length===1)return {ok:false,status:404}
    if(calls.length===2)return {ok:false,status:502}
    return {ok:true,json:async()=>({current:true})}
  },async ms=>waits.push(ms))
  assert.deepEqual(result,{current:true})
  assert.deepEqual(waits,[300,1100])
  assert.deepEqual(calls,[[asset,undefined],[asset+'?retry=1','reload'],[asset+'?retry=2','reload']])
})
test('Recover from an interrupted body and stop after bounded retries',async()=>{
  let count=0
  const pause=async()=>{}
  const response=await load(asset,async()=>{
    if(!count++)return {ok:true,json:async()=>{throw new TypeError('interrupted body')}}
    return {ok:true,json:async()=>42}
  },pause)
  assert.equal(response,42)
  count=0
  await assert.rejects(load(asset,async()=>{count++;throw new Error('offline')},pause),/offline/)
  assert.equal(count,4)
})
test('Do not repeat a denied request or browser cancellation',async()=>{
  let count=0
  const pause=async()=>{}
  await assert.rejects(load(asset,async()=>{count++;return {ok:false,status:403}},pause),/403/)
  await assert.rejects(load(asset,async()=>{count++;throw new DOMException('cancelled','AbortError')},pause),/cancelled/)
  assert.equal(count,2)
})
