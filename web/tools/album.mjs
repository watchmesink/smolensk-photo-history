import {asset,forum,referenceOnly} from '../src/album-model.js'

// Files, constituent frames and atlas groups have different counts.
function printIndex(rows,pairs){
  const known=new Map(rows.map(r=>[r.id,r]))
  const links=new Map()
  function add(id,other,part,mirror,inverse){
    if(!links.has(id))links.set(id,[])
    const entries=links.get(id)
    if(entries.some(([key])=>key===other))throw Error('Repeated print link '+id)
    entries.push(inverse?[other,part,mirror,true]:[other,part,mirror])
  }
  for(const p of pairs){
    const a=known.get(p.first_id),b=known.get(p.second_id)
    if(!a||!b||a.id>=b.id||a.atlas_id!==b.atlas_id||
      [a,b].some(r=>r.status!=='public'||r.kind==='sheet')||
      !['similarity','mirrored','projective','negative'].includes(p.geometry)||
      !['same_view','first_detail','second_detail','sheet_detail'].includes(p.relation)||
      ![p.inliers,p.mutual].every(n=>Number.isSafeInteger(+n))||
      !(+p.inliers>0&&+p.inliers<=+p.mutual&&+p.rmse_px>=0)||
      ![p.first_area,p.second_area].every(n=>n>0&&n<=1))
      throw Error('Review print comparison '+p.first_id+' '+p.second_id)
    const mirror=p.geometry==='mirrored'
    const detail=p.relation==='first_detail'?-1:p.relation==='same_view'?0:1
    const inverse=p.geometry==='negative'
    add(a.id,b.id,detail,mirror,inverse)
    add(b.id,a.id,-detail,mirror,inverse)
  }
  for(const r of rows){
    if(r.also_as&&!links.get(r.id)?.some(([id])=>id===r.also_as))
      throw Error('Unverified print alias '+r.id)
  }
  return links
}

export function groupAlbum(raw,atlas,pairs,collection=[]){
  const archive=new Map()
  for(const r of collection)if(r.aml_id){
    if(!archive.has(r.aml_id))archive.set(r.aml_id,[])
    archive.get(r.aml_id).push(r.id)
  }
  const prints=printIndex(raw,pairs)
  const files=new Map(),groups=new Map(),data=[],seen=new Set()
  for(const r of raw){
    const id=r.id,parent=files.get(r.parent)
    if(seen.has(id)||!r.title_original.trim())throw Error('Missing or repeated album ID '+id)
    seen.add(id)
    if(!r.parent){
      if(id!=='A'+String(files.size+1).padStart(4,'0')||r.frame||r.crop)throw Error('Album order '+id)
      files.set(id,{sheet:r.kind==='sheet',count:0})
    }else{
      const box=r.crop.split(' ').map(Number)
      if(!parent?.sheet || ++parent.count!==Number(r.frame) ||
        id!=='U'+r.parent+String.fromCharCode(96+parent.count) || box.length!==4 ||
        !(box[0]>=0&&box[0]<box[2]&&box[2]<=1&&box[1]>=0&&box[1]<box[3]&&box[3]<=1))
        throw Error('Review frame '+id)
    }
    const available=asset(id)
    if(available){
      if(r.status!=='public'||![r.width,r.height,r.size_bytes].every(n=>Number(n)>0)||
        ![r.sha256,r.thumb_sha256].every(s=>/^[a-f0-9]{64}$/.test(s)))throw Error('Missing asset data '+id)
    }else if(!referenceOnly.has(id)||r.status!=='reference'||r.size_bytes||r.sha256||r.thumb_sha256||r.atlas_id)
      throw Error('Unexpected image '+id)
    if(r.pastvu_ids&&!/^P\d+( P\d+)*$/.test(r.pastvu_ids))throw Error('Review comparisons '+id)
    const p=atlas.get(r.atlas_id)
    if(r.atlas_id){
      if(!p||!['comparison','publication','related'].includes(r.relation)||
        (r.relation==='publication')!==(p.origin==='additional'))throw Error('Review album link '+id)
      if(!groups.has(p.id))groups.set(p.id,[])
      const copies=prints.get(r.id)||[]
      const type=r.title_original.startsWith('Негатив.')?'negative':
        copies.some(([,detail])=>detail<0)?'detail':
        copies.some(([,detail])=>detail>0)?'wide':'print'
      groups.get(p.id).push({...r,type})
    }
    data.push([id,r.title_original,r.kind,r.atlas_id,r.relation,r.pastvu_ids,
      +r.width,+r.height,+r.size_bytes,r.also_as,p?.title===r.title_original?'':p?.title||'',prints.get(id)||[],archive.get(id)||[]])
  }
  if(files.size!==1548||[...files.values()].some(p=>p.sheet!==!!p.count)||raw.some(r=>r.also_as&&!seen.has(r.also_as)))
    throw Error('Incomplete album')
  const json=JSON.stringify(data)
  if(/AF1Qip|googleusercontent|photos\.google\.com|[?&](?:access_token|key|token)=/i.test(json))throw Error('Private album URL')
  return {groups,json}
}

// Only reviewed publications of the exposure are interchangeable in the map.
export function printChoices(rows){
  const order={wide:0,print:1,detail:2,negative:3}
  return rows.filter(r=>r.relation==='publication'&&r.status==='public')
    .sort((a,b)=>order[a.type]-order[b.type]||b.width*b.height-a.width*a.height)
    .map(r=>[r.id,+r.width,+r.height,r.type])
}

export function albumPicture(choices){
  const best=choices[0]
  if(!best)return null
  return [asset(best[0]),asset(best[0],true),forum,'','','Альбом Aml']
}
