import {codePattern,archiveAsset,archivePicture} from '../src/archive-model.js'

// Inventory rows and distinct photos have different units. Only resolved files
// go into the atlas. Non-photographic records retain their own visible IDs.
const sha=/^[a-f0-9]{64}$/
const types=new Set(['photo','sheet','restricted','reverse','plan','document','modern','art'])
const forbidden=/AF1Qip|googleusercontent|photos\.google|drive\.google|resourcekey|[?&](?:access_token|key|token)=/i
function checkEvidence(r,id){
  if(!(+r.inliers>=9 && +r.mutual>=+r.inliers && +r.coverage_a>0 && +r.coverage_b>0 &&
      +r.coverage_a<=1 && +r.coverage_b<=1 && +r.residual>=0 && +r.residual<=1.55 && /^[01]$/.test(r.mirrored)))
    throw Error('Review geometric evidence '+id)
}
// A fragment is a view into an existing sheet, never an extra source file.
// A comparison may link out to a useful landmark without joining the map.
function addPanels(parts,index,atlas,groups){
  const families=new Map(),assets=new Set()
  for(const p of parts){
    const sheet=index.get(p.parent),n=+p.frame
    if(!sheet?.full||sheet.status!=='sheet'||sheet.kind!=='sheet'||sheet.same_file_as||
       index.has(p.id)||!Number.isInteger(n)||n<1||n>7||
       p.id!==sheet.id+String.fromCharCode(96+n)||!p.title_original||
       p.full!=='full/'+p.id+'.png'||p.small!=='small/'+p.id+'.webp'||
       !archiveAsset(p.full.slice(5))||!sha.test(p.sha256)||!sha.test(p.thumb_sha256)||
       assets.has(p.sha256)||!Number.isSafeInteger(+p.size_bytes)||+p.size_bytes<1)
      throw Error('Invalid sheet fragment '+p.id)
    const [x,y,w,h]=[p.left,p.top,p.width,p.height].map(Number)
    if(![x,y,w,h].every(Number.isSafeInteger)||!p.left||!p.top||x<0||y<0||w<1||h<1||
       x+w>+sheet.width||y+h>+sheet.height)throw Error('Invalid rectangle '+p.id)
    const target=atlas.get(p.atlas_id)
    if(!['placement','match','comparison','open'].includes(p.relation)||
       !!target!==['placement','match'].includes(p.relation)||!!target!==!!p.atlas_id||
       !!p.compare_to!==(p.relation==='comparison')||p.compare_to&&!atlas.has(p.compare_to)||
       !!p.reference!==(p.relation==='match')||(!target&&!p.comment))
      throw Error('Invalid fragment link '+p.id)
    if(p.relation==='match'){
      const ref=index.get(p.reference)
      if(ref?(ref.parent||ref.atlas_id!==p.atlas_id):p.reference!==p.atlas_id)
        throw Error('Wrong fragment reference '+p.id)
      checkEvidence(p,p.id)
    }else if([p.inliers,p.mutual,p.coverage_a,p.coverage_b,p.residual,p.mirrored].some(Boolean)){
      throw Error('Unexpected fragment evidence '+p.id)
    }
    const r={...p,kind:'photo',review:p.relation}
    if(target){
      if(!groups.has(target.id))groups.set(target.id,[])
      groups.get(target.id).push(r)
    }
    assets.add(p.sha256)
    if(!families.has(sheet.id))families.set(sheet.id,new Set())
    families.get(sheet.id).add(n)
    index.set(p.id,r)
  }
  for(const sheet of index.values()){
    if(sheet.status!=='sheet')continue
    const frames=families.get(sheet.same_file_as||sheet.id)
    if(!frames||frames.size<2||Math.max(...frames)!==frames.size)
      throw Error('Missing sheet fragments '+sheet.id)
  }
}
export function groupArchive(rows,folders,copies,atlas,aml,decisions=[],panels=[]){
  const groups=new Map(),index=new Map(),paths=new Map(),prints=new Map(),entries=[],sections={}
  const lookup=new Map(aml.map(r=>[r.id,r]))
  for(const s of folders){
    if(!/^[BDTU]\d\d$/.test(s.section)||sections[s.section]||!s.name_original||
       !['bridges','city','tanks'].includes(s.category))throw Error('Invalid collection folder')
    sections[s.section]=[s.category,s.name_original,+s.entries]
  }
  for(const r of rows){
    const id=r.id,other=index.get(r.same_file_as),target=atlas.get(r.atlas_id)
    if(!codePattern.test(id)||index.has(id)||r.section!==id.slice(0,3)||!sections[r.section]||
       !types.has(r.kind)||!r.title_original||!['context','sheet','open','mapped'].includes(r.status))
      throw Error('Invalid collection item '+id)
    const present=['photo','sheet','reverse'].includes(r.kind)
    if(!!r.full!==present||!!r.small!==present)throw Error('Publication status '+id)
    if(present){
      const base=r.same_file_as||id
      if(!archiveAsset(r.full.slice(5))||!r.full.startsWith('full/'+base+'.')||
         r.small!=='small/'+base+'.webp'||!sha.test(r.sha256)||!sha.test(r.thumb_sha256)||
         !sha.test(r.input_sha256)||!(+r.size_bytes>0&&+r.width>0&&+r.height>0))
        throw Error('Invalid collection file '+id)
      if(r.same_file_as){
        if(!other||other.full!==r.full||other.sha256!==r.sha256||other.thumb_sha256!==r.thumb_sha256||
           other.atlas_id!==r.atlas_id||other.input_sha256!==r.input_sha256)throw Error('Invalid file alias '+id)
      }else if(paths.has(r.sha256))throw Error('Repeated bytes '+id)
      paths.set(r.sha256,r.full)
    }else if(r.width||r.height||r.size_bytes||r.sha256||r.thumb_sha256||r.same_file_as)throw Error('Metadata only '+id)
    if(r.comparison_id)checkEvidence(r,id)
    if(r.aml_id){
      const a=lookup.get(r.aml_id)
      if(!a||a.relation==='related'||a.atlas_id&&a.atlas_id!==r.atlas_id)throw Error('Review Aml link '+id)
    }
    if(!!target!==(r.status==='mapped')||!!target!==!!r.atlas_id)
      throw Error('Unknown archive point '+id)
    if(target){
      if(!['photo','reverse','restricted'].includes(r.kind)||['U04','B02','T13'].includes(r.section)||!r.comparison_id&&!r.via&&r.review!=='placement')
        throw Error('Review linked archive item '+id)
      if(!groups.has(target.id))groups.set(target.id,[])
      groups.get(target.id).push(r)
    }
    index.set(id,r)
    prints.set(id,[])
  }
  addPanels(panels,index,atlas,groups)
  const placed=new Map()
  for(const s of decisions){
    if(placed.has(s.item_id)||!['primary','reprint'].includes(s.relation)||s.finding.length<64||!s.controls||
       !/^(?:P\d+ ){4}P\d+$/.test(s.nearest_pastvu)||s.similarity_scores.split(' ').length!==5||
       !s.similarity_scores.split(' ').every(n=>Number.isFinite(+n)&&+n>=-1&&+n<=1))
      throw Error('Review archive location evidence '+s.item_id)
    placed.set(s.item_id,s)
  }
  for(const r of index.values()){
    const d=placed.get(r.id)
    if(d){
      const p=atlas.get(r.atlas_id)
      if(!p||p.origin!=='additional'||p.id!==d.atlas_id||r.review!=='placement'||
         !['photo','reverse','restricted'].includes(r.kind)||r.via||r.comparison_id||r.aml_id||
         (d.relation==='primary')!==(p.id==='DS'+r.id.replace('-','')))
        throw Error('Invalid collection placement '+r.id)
      if(d.relation==='primary'&&p.url!=='https://smolensk-production.up.railway.app/archive.html?id='+r.id)
        throw Error('Invalid archive source '+r.id)
    }else if(r.review==='placement'||(!r.parent&&/^DS[BDTU]\d{5}[a-g]?$/.test(r.atlas_id)))throw Error('Missing exposure audit '+r.id)
  }
  if([...placed.keys()].some(id=>!index.has(id)))throw Error('Unexpected collection placement')
  for(const r of copies){
    const a=index.get(r.first),b=index.get(r.second)
    if(!a?.full||!b?.full||a.id>=b.id||a.atlas_id!==b.atlas_id||!['identical','print'].includes(r.relation)||
       (r.relation==='identical')!==(a.sha256===b.sha256)||!['0','1','-1'].includes(r.crop)||
       prints.get(a.id).some(([id])=>id===b.id))throw Error('Review archive prints '+r.first+' '+r.second)
    if(r.relation!=='identical')checkEvidence(r,r.first)
    prints.get(a.id).push([b.id,+r.crop,+r.mirrored,0,r.relation==='identical'])
    prints.get(b.id).push([a.id,-r.crop,+r.mirrored,0,r.relation==='identical'])
  }
  for(const r of rows){
    const id=r.id,point=atlas.get(r.atlas_id)
    if(r.via&&(!prints.get(id).some(([k])=>k===r.via)||index.get(r.via).via))throw Error('Invalid intermediary '+id)
    const pv=point?.origin==='pastvu'?point.member_ids.split(' ').filter(k=>/^P\d+$/.test(k)).join(' '):''
    entries.push([id,r.title_original,r.kind,r.status,r.atlas_id,pv,
      +r.width,+r.height,+r.size_bytes,r.full.slice(5),r.aml_id,r.filename_original.replace(/^'(?=[=+@-])/,''),
      r.comment,r.credit,r.same_file_as,prints.get(id)])
  }
  for(const s of folders){
    const items=rows.filter(r=>r.section===s.section)
    if(items.length!==+s.entries||items.filter(r=>r.full).length!==+s.available||items.filter(r=>r.atlas_id).length!==+s.linked)
      throw Error('Review counts for '+s.section)
  }
  if(rows.length!==1026||index.size!==rows.length+panels.length||folders.length!==57||paths.size!==945||rows.filter(r=>r.full).length!==976)
    throw Error('Incomplete collection release')
  const fragments=panels.map(p=>{
    const point=atlas.get(p.atlas_id)
    const pv=point?.origin==='pastvu'?point.member_ids.split(' ').filter(k=>/^P\d+$/.test(k)).join(' '):''
    return [p.id,p.title_original,p.atlas_id,pv,p.full.slice(5),+p.size_bytes,+p.width,+p.height,
      p.relation,p.compare_to,p.comment,codePattern.test(p.reference)?p.reference:'']
  })
  const json=JSON.stringify({sections,entries,fragments})
  if(forbidden.test(json))throw Error('Private collection URL')
  return {groups,json}
}

export function archiveChoices(rows){
  return rows.filter(r=>r.full&&!r.same_file_as&&['photo','reverse'].includes(r.kind))
    .sort((a,b)=>Number(!!a.parent)-Number(!!b.parent) || Number(a.kind==='reverse')-Number(b.kind==='reverse') || b.width*b.height-a.width*a.height)
    .map(r=>[r.id,+r.width,+r.height,'archive',r.full.slice(5)])
}
export function collectionPicture(choices){
  const best=choices[0]
  return best?archivePicture(best[0],best[4]):null
}
