// Paths are minted here from stable inventory codes, never from a provider URL.
export const archiveMedia='https://smolensk-archive-production.up.railway.app'
export const inventory='https://github.com/watchmesink/smolensk-photo-history/tree/main/base/methods/smolensk-collection'
export const codePattern=/^[BDTU]\d{2}-\d{3}$/
export const archivePage=id=>'archive.html?id='+encodeURIComponent(id)
export function archiveAsset(file,small=false){
  if(!/^[BDTU]\d{2}-\d{3}\.(?:jpg|png|webp)$/.test(file))return ''
  return archiveMedia+(small?'/small/'+file.split('.')[0]+'.webp':'/full/'+file)
}
export const archivePicture=(id,file)=>[archiveAsset(file),archiveAsset(file,true),
  archivePage(id),'','','Собрание Smolensk · '+id]

export const archiveFilters={all:'Все',map:'На карте',open:'Ищем место',bridges:'Мосты',tanks:'Техника',city:'Город',prints:'Копии и детали',sheets:'Листы',reverse:'С оборотом',context:'Для сравнения',text:'Только описание'}
export const archiveKinds={reverse:'Снимок с оборотом',restricted:'Только описание',document:'Документ',plan:'План или схема',modern:'Современный вид'}
const normalize=t=>String(t||'').toLowerCase().replaceAll('ё','е').replace(/[^a-zа-я0-9]+/gu,' ').trim()
export function indexArchive({sections,entries}){
  const files=entries.map(([id,title,kind,status,point,pv,w,h,size,filename,aml,original,note,credit,alias,prints])=>{
    const code=id.slice(0,3)
    const [category,folder]=sections[code]
    const text=normalize([id,code,title,point,pv,original,folder,aml,note,credit,alias].join(' '))
    return {id,title,kind,status,point,pv,w,h,size,filename,aml,original,note,credit,alias,prints,
      code,category,folder,text,available:!!filename,mapped:!!point,file:id,children:[]}
  })
  return {all:files,files,byId:new Map(files.map(p=>[p.id,p])),sections}
}
export function archiveSelected(index,view,q='',section=''){
  const str=normalize(q),parts=str.split(' ').filter(Boolean)
  const exact=/^[bdtu]\d\d \d{3}$/.test(str)
  return index.files.filter(p=>{
    if(section&&section!==p.code)return false
    if(view==='text'&&p.available||view==='prints'&&!p.prints.length)return false
    if(view==='map'&&!p.mapped||view==='sheets'&&p.status!=='sheet')return false
    if(view==='reverse'&&p.kind!=='reverse'||view==='context'&&p.status!=='context')return false
    if(view==='open'&&p.status!=='open')return false
    if(['bridges','tanks','city'].includes(view)&&p.category!==view)return false
    if(exact)return p.id.toLowerCase()===str.replace(' ','-')
    return parts.every(v=>p.text.includes(v))
  })
}
