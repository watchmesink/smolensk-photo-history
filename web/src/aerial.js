import {archivePicture,archivePage} from './archive-model.js'

// Related crops keep one exposure ID. Only the displayed ground area changes.
export const aerialId='DST12012'
export const areaCodes=['T12-012','T12-013','T20-002','T25-007']

export function readFrames(rows,collection){
  const files=new Set(collection.map(r=>r.id))
  const seen=new Set()
  const frames=rows.map(r=>{
    const id=r.item_id
    if(!files.has(id)||!areaCodes.includes(id)||seen.has(id)||r.atlas_id!==aerialId||!r.label_original)
      throw Error('Invalid aerial reference '+id)
    seen.add(id)
    const coords=key=>[Number(r[key+'_lat']),Number(r[key+'_lon'])]
    const corners=['tl','tr','br','bl'].map(coords), center=coords('center')
    if(![...corners,center].every(([y,x])=>y>54.77&&y<54.82&&x>32.025&&x<32.08))
      throw Error('Aerial coordinates outside the city '+id)
    const turn=corners.map(([y,x],i)=>{
      const [v,u]=corners[(i+1)%4]
      return (u-x)*(center[0]-y)-(v-y)*(center[1]-x)
    })
    if(turn.some(v=>v>=-1e-8))throw Error('Aerial corner order '+id)
    return {id,label:r.label_original,corners,center}
  })
  if(seen.size!==areaCodes.length)throw Error('Missing aerial crop')
  return frames
}

export function asAerial(p,frames,id){
  if(p.id!==aerialId||!frames?.length)return p
  const area=frames.find(r=>r.id===id)||frames[0]
  const print=p.variants.find(v=>v[0]===area.id)
  if(!print)return p
  const variants=[print,...p.variants.filter(v=>v!==print)]
  const [lat,lon]=area.center
  return {...p,lat,lon,area,frames,variants,
    picture:archivePicture(area.id,print[4]),url:new URL(archivePage(area.id),p.url).href,
    locator:'Собрание Smolensk · '+area.id,
    title:area.id===areaCodes[0]?'Заднепровье с воздуха. '+area.label:area.label+' с воздуха',place:'Метка в центре фрагмента. Контур на карте приблизительный.'}
}
