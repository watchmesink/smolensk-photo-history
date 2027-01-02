// Paths are minted here from stable inventory codes, never from a provider URL.
export const archiveMedia='https://smolensk-archive-production.up.railway.app'
export const inventory='https://github.com/watchmesink/smolensk-photo-history/tree/main/base/methods/smolensk-collection'
export const codePattern=/^[BDTU]\d{2}-\d{3}$/
export const panelPattern=/^[BT]\d{2}-\d{3}[a-g]$/
export const archivePage=id=>'archive.html?id='+encodeURIComponent(id)
export function archiveAsset(file,small=false){
  if(!/^[BDTU]\d{2}-\d{3}\.(?:jpg|png|webp)$/.test(file)&&!/^[BT]\d{2}-\d{3}[a-g]\.png$/.test(file))return ''
  return archiveMedia+(small?'/small/'+file.split('.')[0]+'.webp':'/full/'+file)
}
export const archivePicture=(id,file)=>[archiveAsset(file),archiveAsset(file,true),
  archivePage(id),'','','Собрание Smolensk · '+id]

export const archiveFilters={all:'Все',map:'На карте',open:'Ищем место',bridges:'Мосты',tanks:'Техника',city:'Город',prints:'Копии и детали',sheets:'Листы',panels:'Фрагменты',reverse:'С оборотом',context:'Для сравнения',text:'Только описание'}
export const archiveKinds={reverse:'Снимок с оборотом',restricted:'Только описание',document:'Документ',plan:'План или схема',modern:'Современный вид'}
const normalize=t=>String(t||'').toLowerCase().replaceAll('ё','е').replace(/[^a-zа-я0-9]+/gu,' ').trim()
export function indexArchive({sections,entries,fragments=[]}){
  const files=entries.map(([id,title,kind,status,point,pv,w,h,size,filename,aml,original,note,credit,alias,prints])=>{
    const code=id.slice(0,3)
    const [category,folder]=sections[code]
    const text=normalize([id,code,title,point,pv,original,folder,aml,note,credit,alias].join(' '))
    return {id,title,kind,status,point,pv,w,h,size,filename,aml,original,note,credit,alias,prints,
      code,category,folder,text,available:!!filename,mapped:!!point,file:id,children:[]}
  })
  const byId=new Map(files.map(p=>[p.id,p]))
  const panels=fragments.map(([id,title,point,pv,filename,size,w,h,relation,compare,note,reference])=>{
    const file=id.slice(0,-1),sheet=byId.get(file)
    const {code,category,folder,original}=sheet
    const text=normalize([id,title,point,pv,original,folder,note,compare,reference].join(' '))
    const panel={id,title,point,pv,filename,size,w,h,note,reference,compare,relation,file,original,
      kind:'photo',status:point?'mapped':'open',mapped:!!point,available:true,
      text,code,category,folder,prints:[],children:[]}
    sheet.children.push(panel)
    byId.set(id,panel)
    return panel
  })
  for(const p of files){
    if(p.status==='sheet'&&p.alias)p.children=byId.get(p.alias).children
  }
  return {all:files.concat(panels),files,panels,byId,sections}
}
export function archiveSelected(index,view,q='',section=''){
  const str=normalize(q),parts=str.split(' ').filter(Boolean)
  const exact=/^[bdtu]\d\d \d{3}[a-g]?$/.test(str)
  const pool=view==='panels'?index.panels:view==='map'||view==='open'||str?index.all:index.files
  return pool.filter(p=>{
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
