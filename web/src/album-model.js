import {archivePicture} from './archive-model.js'
// Public IDs only. Never pass through Google sharing keys or expiring preview URLs.
export const media='https://smolensk-aml-production.up.railway.app'
export const forum='https://forum.smolensk.ws/viewtopic.php?p=10094095#p10094095'
export const referenceOnly=new Set(['A0798','A0800','A0801'])
export function asset(id,small=false){
  if(!/^(?:A\d{4}|UA\d{4}[a-z])$/.test(id)||referenceOnly.has(id))return ''
  const dir=small?'small':id.startsWith('U')?'panel':'original'
  return media+'/'+dir+'/'+id+(small?'.webp':'.jpg')
}
export const number=id=>Number(id.match(/\d+/)?.[0])
export const label=id=>'№ '+number(id)+(id.startsWith('U')?' · '+(id.charCodeAt(6)-96):'')
export const part=id=>'album.html?id='+encodeURIComponent(id)
export function viewerPrints(p){
  if(!p?.variants?.length)return []
  const types={wide:'Общий вид',print:'Отпечаток',detail:'Деталь',negative:'Негатив'}
  const options=p.variants.map(([id,w,h,type,file])=>type==='archive'?{
    id,text:'Архив '+id+' · '+w+' × '+h,picture:archivePicture(id,file)
  }:({
    id,text:types[type]+' '+label(id)+' · '+w+' × '+h,
    picture:[asset(id),asset(id,true),forum,'','','Альбом Aml']
  }))
  if(p.picture[0]!==options[0].picture[0])options.unshift({id:'',text:'Снимок у источника',picture:p.picture})
  return options
}
export function indexAlbum(raw) {
  const all=raw.map(([id,title,kind,point,link,pv,w,h,size,also,place,prints=[],archive=[]])=>({
    id,title,kind,point,link,pv,w,h,size,also,place,prints,archive,children:[],
    file:id.startsWith('U')?id.slice(1,6):id,available:!!size,
  }))
  const byId=new Map(all.map(p=>[p.id,p]))
  const files=all.filter(p=>p.file===p.id)
  for(const p of all){
    if(p.file!==p.id)byId.get(p.file).children.push(p)
  }
  for(const p of all){
    p.prints.sort(([a],[b])=>{
      const x=byId.get(a),y=byId.get(b)
      return y.w*y.h-x.w*x.h || a.localeCompare(b)
    })
    p.mapped=!!p.point||p.children.some(c=>c.point)
    p.text=normalize([p.id,p.title,p.place,p.point,p.pv,p.also,p.archive.join(' '),
      ...p.children.flatMap(c=>[c.title,c.id,c.point,c.pv,c.place])].join(' '))
  }
  return {all,files,byId}
}
const normalize=t=>String(t||'').toLowerCase().replaceAll('ё','е').replace(/[^a-zа-я0-9]+/gu,' ').trim()
export const filters={all:'Все',map:'На карте',open:'Без места',sheets:'Листы',frames:'Фрагменты',prints:'Копии и детали'}
export function selected(index,mode,q=''){
  const str=normalize(q),match=/^(?:[aа])?0*(\d{1,4})$/.exec(str)
  const frame=/^u[aа]\d{4}[a-z]$/.test(str)
  const parts=str.split(' ').filter(Boolean)
  const pool=mode==='prints'?index.all.filter(p=>p.prints.length):mode==='frames'||frame?index.all.filter(p=>p.id!==p.file):index.files
  return pool.filter(p=>{
    if(mode==='map'&&!p.mapped||mode==='open'&&p.mapped||mode==='sheets'&&!p.children.length)return false
    if(match)return number(p.id)===Number(match[1])
    if(frame)return p.id.toLowerCase()===str.replace('а','a')
    return parts.every(v=>p.text.includes(v))
  })
}
