import {asset as amlAsset,forum,label as amlLabel,indexAlbum,filters as amlFilters,selected as amlSelected,part} from './album-model.js'
import {archiveAsset,archiveFilters,archiveKinds,archiveSelected,archivePage,inventory,indexArchive} from './archive-model.js'
import {areaCodes} from './aerial.js'
import {hydrateIcons,icon} from './icons.js'
import {esc,external,button} from './cards.js'
import {fmt,word} from './model.js'
import {load} from './load.js'

const el=id=>document.getElementById(id)
const query=el('query'),viewer=el('enlarge'),info=el('albumInfo'),area=el('mediaArea')
const archive=__ARCHIVE__
const section=el('section')
const pageName=archive?'archive.html':'album.html'
const filters=archive?archiveFilters:amlFilters
const label=archive?id=>id:amlLabel
const asset=archive?(id,small)=>archiveAsset(catalog.byId.get(id)?.filename,small):amlAsset
const linkedCollection=p=>p.archive?.length?
  '<p class="archiveMeta">Собрание Smolensk · '+p.archive.map(k=>'<a href="'+archivePage(k)+'">'+k+'</a>').join(' · ')+'</p>':''
function description(p){
  if(!archive)return linkedCollection(p)
  const aml=p.aml?'<p class="archiveMeta"><a href="'+part(p.aml)+'">Альбом Aml · '+amlLabel(p.aml)+'</a></p>':''
  const folder='archive.html?folder='+p.code
  const internal=(k,t)=>'<p class="archiveMeta"><a data-select="'+k+'" href="'+esc(url(k))+'">'+esc(t)+' · '+k+'</a></p>'
  return '<p class="archiveMeta"><a href="'+folder+'">'+esc(p.folder)+'</a></p>'+
    (p.file!==p.id?internal(p.file,'Весь лист'):'')+
    (p.reference?internal(p.reference,'Снимок отдельно'):'')+
    (p.compare?'<p class="archiveMeta"><a href="./?id='+p.compare+'">Сравнить на карте · '+p.compare+'</a></p>':'')+
    (p.note?'<p>'+esc(p.note)+'</p>':'')+aml+
    (p.credit?'<p>'+esc(p.credit)+'</p>':'')+
    '<p class="archiveMeta">Файл · '+esc(p.original)+'</p>'
}
function notice(p){
  if(!archive)return 'Для публикации этого файла нужно отдельное разрешение. В описи сохранены номер и описание.'
  if(p.id==='T04-024')return 'В исходном собрании для этого файла отключено скачивание.'
  if(p.kind==='restricted')return 'Для этого снимка сохранена только запись об источнике и авторстве.'
  return 'Вспомогательный материал. В описи сохранены номер и название.'
}
const baseTitle=document.title
const size=48
let catalog,rows,view='all',page=1,current,zoom=1,slideStart,feedbackTimer
const frameTitle=n=>fmt(n)+' '+(archive?word(n,'фрагмент','фрагмента','фрагментов'):word(n,'кадр','кадра','кадров'))
const kind={...archiveKinds,photo:'Фотография',sheet:'Составной лист',film:'Кадр кинохроники',art:'Иллюстрация',outside:'За пределами города'}
const hint=p=>!p.available?'Только описание':p.children.length?frameTitle(p.children.length):
  p.status==='context'&&p.kind==='photo'?'Для сравнения':p.kind!=='photo'?kind[p.kind]:p.mapped?'На карте':'Без места'
const heading=p=>p.children.length&&!archive?'Составной лист · '+frameTitle(p.children.length):p.title
function url(id='',q=query.value,mode=view,n=page,folder=section?.value){
  const u=new URL(pageName,location.href)
  if(folder)u.searchParams.set('folder',folder)
  if(q.trim())u.searchParams.set('q',q.trim())
  if(mode!=='all')u.searchParams.set('show',mode)
  if(n>1)u.searchParams.set('page',String(n))
  if(id)u.searchParams.set('id',id)
  return u
}
function message(text){
  clearTimeout(feedbackTimer)
  el('albumFeedback').textContent=text
  feedbackTimer=setTimeout(()=>{el('albumFeedback').textContent=''},2600)
}
function thumb(p) {
  return p.available?'<img loading="lazy" decoding="async" src="'+asset(p.id,true)+'" alt="'+esc(p.title)+'">':icon('book',26)
}
function tile(p){
  return '<a class="albumCard" href="'+esc(url(p.id))+'" data-select="'+p.id+'"><div class="albumThumb">'+thumb(p)+
    (p.children.length?'<span class="albumFrames">'+icon('layers',15)+p.children.length+'</span>':'')+
    '</div><div class="albumCaption"><b>'+label(p.id)+'</b><span'+(p.mapped?' class="withPoint"':'')+'>'+
    (p.mapped?icon('pin',14):'')+hint(p)+'</span></div><h2>'+esc(heading(p))+'</h2></a>'
}
function pager(total){
  if(total<2)return ''
  let result=button('Назад','left','data-page="'+(page-1)+'"','plain',page===1?'disabled':'')
  let last=0
  for(let n=1;n<=total;n++){
    if(n===1||n===total||Math.abs(n-page)<=1){
      if(n>last+1)result+='<span>…</span>'
      result+='<button data-page="'+n+'" aria-label="Страница '+n+'" class="plain"'+(n===page?' aria-current="page"':'')+'>'+n+'</button>'
      last=n
    }
  }
  return result+button('Дальше','right','data-page="'+(page+1)+'"','plain',page===total?'disabled':'')
}
function refresh(changeUrl=false,move=false){
  rows=archive?archiveSelected(catalog,view,query.value,section.value):amlSelected(catalog,view,query.value)
  const total=Math.ceil(rows.length/size)
  page=Math.max(1,Math.min(total,page))
  el('clear').hidden=!query.value
  const n=(page-1)*size,items=rows.slice(n,n+size)
  el('categories').innerHTML=Object.entries(filters).map(([id,title])=>
    '<button data-category="'+id+'" aria-pressed="'+(view===id)+'">'+title+'</button>').join('')
  el('showing').textContent=rows.length?(n+1)+'–'+(n+items.length)+' из '+fmt(rows.length):'Нет результатов'
  el('albumGrid').innerHTML=items.map(tile).join('')||
    '<div class="albumEmpty"><h2>Совпадений нет</h2><button class="action" data-reset>Все файлы</button></div>'
  el('pages').innerHTML=pager(total)
  if(changeUrl)history.replaceState(null,'',url())
  if(move)window.scrollTo(0,0)
}
function showZoom(n,at){
  const image=area.querySelector('img')
  if(!image)return
  const b=image.getBoundingClientRect()
  const x=at?(at.clientX-b.left)/b.width:.5,y=at?(at.clientY-b.top)/b.height:.5
  zoom=n
  area.classList.toggle('zoomed',n===2)
  el('zoom').innerHTML=icon(n===1?'plus':'minus')
  const title=n===1?'Увеличить фотографию':'Уместить фотографию'
  el('zoom').title=title
  el('zoom').setAttribute('aria-label',title)
  area.scrollLeft=n===1?0:x*image.width-area.clientWidth/2
  area.scrollTop=n===1?0:y*image.height-area.clientHeight/2
}
function printList(p){
  if(!p.prints.length)return ''
  return '<section class="printList"><h3>Другие версии кадра</h3>'+
    p.prints.map(([id,crop,flipped,inverse,exact])=>{
      const next=catalog.byId.get(id)
      const type=exact?'Точная копия':inverse?(next.title.startsWith('Негатив')?'Негатив':'Позитив'):flipped?'Зеркальная копия':crop>0?'Деталь':crop<0?'Общий вид':'Другой отпечаток'
      return '<a data-select="'+id+'" href="'+esc(url(id))+'">'+thumb(next)+
        '<span>'+label(id)+' · '+type+'<small>'+next.w+' × '+next.h+'</small></span>'+icon('right',16)+'</a>'
    }).join('')+'</section>'
}
function renderPhoto(p){
  const parent=catalog.byId.get(p.file)
  const pos=position()
  el('sequence').textContent=(archive?'Собрание Smolensk':'Альбом Aml')+'  ·  '+label(p.id)
  document.title=label(p.id)+' · '+heading(p)+' · Смоленск'
  el('zoom').hidden=!p.available
  viewer.querySelectorAll('[data-turn]').forEach(a=>a.disabled=pos.list.length<2)
  area.classList.remove('zoomed')
  area.style.setProperty('--nativeWidth',(p.w||0)+'px')
  area.innerHTML=p.available?
    '<img src="'+asset(p.id)+'" alt="'+esc(p.title)+'" fetchpriority="high" decoding="async" draggable="false">':
    '<div class="textOnly">'+icon('book',32)+'<p>'+notice(p)+'</p></div>'
  zoom=1
  if(p.available)showZoom(1)
  const urlset=p.pv?p.pv.split(' ').map(id=>external('https://pastvu.com/p/'+id.slice(1),'PastVu '+id.slice(1)+' '+icon('out',12))).join(' · '):''
  const where=p.point?'<a class="action" href="./?id='+(archive&&areaCodes.includes(p.id)?p.id:p.point)+'">'+icon('map',18)+(p.link==='related'?'Сравнить на карте':'Открыть на карте')+'</a>':
    p.children.length?'':
    p.compare?'<p>Совпадение кадра пока не подтверждено.</p>':
    ['photo','reverse'].includes(p.kind)&&p.status!=='context'?'<p>Место съёмки пока не установлено.</p>':''
  const cross=p.link==='related'?'<p>Для сравнения показан тот же объект или участок. Совпадение кадра не установлено.</p>':''
  const sizeInfo=p.available?p.w+' × '+p.h+' · '+fmt(Math.round(p.size/1024))+' КБ':'Только описание'
  const alternatives=p.prints.length?' <button class="morePrints" data-prints>Ещё '+p.prints.length+' '+word(p.prints.length,'версия','версии','версий')+'</button>':''
  const jump=parent.children.length?' <button class="morePrints" data-viewparts aria-controls="filmstrip">Кадры на листе · '+parent.children.length+'</button>':''
  el('albumDescription').innerHTML=
    '<div class="fileCaption">'+esc(archive&&p.file!==p.id?'Фрагмент листа':kind[p.kind])+' · <span>'+p.id+'</span></div>'+
    '<h2>'+esc(heading(p))+'</h2>'+
    (p.place?'<p>'+esc(p.place)+'</p>':'')+
    '<p class="albumFacts">'+sizeInfo+jump+alternatives+'</p>'+where+cross+
    (p.available?external(asset(p.id),(p.id==='T07-014'?'Полный размер · PNG':p.file===p.id?'Исходный файл':'Открыть фрагмент')+' '+icon('out',15),'fileLink'):'')+
    (urlset?'<p>'+urlset+'</p>':'')+
    description(p)+printList(p)+
    '<p class="albumSource">'+(archive?external(inventory,'Опись собрания Smolensk'):external(forum,'Источник · Aml на Смоленском форуме'))+'</p>'
  const family=parent.children.length?[parent,...parent.children]:[]
  const strip=el('filmstrip')
  strip.innerHTML=family.map(c=>'<button data-select="'+c.id+'" title="'+esc(heading(c))+'"'+(p===c?' aria-current="true"':'')+'>'+
    thumb(c)+'<span>'+(c===parent?'Весь лист':label(c.id))+'</span></button>').join('')
  strip.hidden=!family.length
  strip.querySelector('[aria-current]')?.scrollIntoView({block:'nearest',inline:'nearest'})
  viewer.querySelector('.albumNotes').scrollTop=0
  message('')
}
function position(){
  const p=current
  // Keep the selected context. Entering a sheet's strip steps between its individual frames.
  const list=rows.includes(p)?rows:p.file!==p.id?catalog.byId.get(p.file).children:catalog.files
  return {list,index:list.indexOf(p)}
}
function open(p,touchUrl=true){
  if(!p)return
  current=p
  if(touchUrl){
    if(!viewer.open)history.pushState({viewer:true},'',url(p.id))
    else history.replaceState(history.state,'',url(p.id))
  }
  if(!viewer.open)viewer.showModal()
  renderPhoto(p)
}
function turn(delta){
  const {list,index}=position()
  open(list[(index+delta+list.length)%list.length])
}
function close(){
  if(!viewer.open)return
  if(history.state?.viewer){history.back();return}
  viewer.close()
  document.title=baseTitle
  current=null
  history.replaceState(null,'',url())
}
function sync(){
  const params=new URLSearchParams(location.search)
  query.value=(params.get('q')||'').slice(0,100)
  const show=params.get('show')
  view=archive&&show==='mapped'?'map':Object.hasOwn(filters,show)?show:'all'
  const p=catalog.byId.get(params.get('id'))
  if(section)section.value=Object.hasOwn(catalog.sections,params.get('folder'))?params.get('folder'):''
  page=parseInt(params.get('page'),10)||(p&&!query.value&&view==='all'?Math.ceil((catalog.files.indexOf(catalog.byId.get(p.file))+1)/size):1)
  refresh()
  if(p)open(p,false)
  else{
    if(viewer.open)viewer.close()
    current=null
    document.title=baseTitle
  }
}
function events(){
  addEventListener('popstate',sync)
  query.oninput=()=>{page=1;refresh(true,true)}
  el('clear').onclick=()=>{query.value='';query.oninput();query.focus()}
  el('aboutButton').onclick=()=>info.showModal()
  el('copy').onclick=async()=>{
    const link=url(current.id,'','all',1,'').href
    try{await navigator.clipboard.writeText(link);message('Ссылка скопирована')}
    catch{message(link)}
  }
  el('zoom').onclick=()=>showZoom(zoom===1?2:1)
  el('back').onclick=close
  viewer.oncancel=e=>{e.preventDefault();close()}
  area.addEventListener('touchstart',e=>{
    slideStart=zoom===1&&e.touches.length===1?e.touches[0]:null
  },{passive:true})
  area.addEventListener('touchend',e=>{
    if(slideStart&&zoom===1){
      const x=slideStart.clientX-e.changedTouches[0].clientX,y=slideStart.clientY-e.changedTouches[0].clientY
      if(Math.abs(x)>60&&Math.abs(x)>2*Math.abs(y))turn(Math.sign(x))
    }
    slideStart=null
  },{passive:true})
  document.addEventListener('click',e=>{
    if(e.ctrlKey||e.shiftKey||e.metaKey||e.altKey||e.button>0)return
    if(e.target.closest('#mediaArea img')){showZoom(zoom===1?2:1,e);return}
    const target=e.target.closest('button,a')
    if(!target)return
    const a=target.dataset
    if(a.select){e.preventDefault();open(catalog.byId.get(a.select))}
    if('viewparts'in a){
      const currentButton=el('filmstrip').querySelector('[aria-current]')
      currentButton?.scrollIntoView({block:'center',inline:'nearest'})
      currentButton?.focus({preventScroll:true})
    }
    if('prints'in a){
      const section=el('albumDescription').querySelector('.printList')
      section?.scrollIntoView({block:'start'})
      section?.querySelector('a')?.focus({preventScroll:true})
    }
    if(a.turn)turn(Number(a.turn))
    if(a.page){page=+a.page;refresh(true,true)}
    if(a.category){view=a.category;page=1;refresh(true,true)}
    if('reset'in a){if(section)section.value='';view='all';query.value='';page=1;refresh(true,true)}
    if('info'in a)info.showModal()
    if('dismiss'in a)info.close()
  })
  document.addEventListener('keydown',e=>{
    if(info.open||e.altKey||e.ctrlKey||e.metaKey)return
    if(viewer.open){
      if(['ArrowRight','ArrowLeft'].includes(e.key)&&zoom===1){e.preventDefault();turn(e.key==='ArrowRight'?1:-1)}
      return
    }
    if(e.target===section)return
    if(e.target===query){if(e.key==='Enter'&&rows.length===1){e.preventDefault();open(rows[0])}return}
    if(e.key==='/'){e.preventDefault();query.focus()}
  })
  document.addEventListener('error',e=>{
    if(e.target.tagName!=='IMG')return
    if(area.contains(e.target)){
      area.innerHTML='<div class="textOnly"><p>Не удалось открыть файл</p><button class="action" data-select="'+current.id+'">Повторить</button></div>'
      el('zoom').hidden=true
    }else if(e.target.closest('.albumThumb'))e.target.outerHTML=icon('image',22)
  },true)
}
function folders(){
  if(!section)return
  section.innerHTML='<option value="">Все папки</option>'+Object.entries(catalog.sections)
    .map(([id,[,folder,count]])=>'<option value="'+id+'">'+id+' · '+esc(folder)+' ('+count+')</option>').join('')
  section.onchange=()=>{view='all';page=1;refresh(true,true)}
}
async function start(){
  hydrateIcons()
  catalog=(archive?indexArchive:indexAlbum)(await load(__ALBUM__))
  folders()
  const files=catalog.files,frames=catalog.all.length-files.length
  const mapGroups=archive?new Set(catalog.all.filter(p=>p.mapped).map(p=>p.point)).size:0
  el('albumSummary').textContent=archive?
    fmt(files.length)+' записей · '+fmt(files.filter(p=>p.available).length)+' с изображением · '+frameTitle(frames)+' на листах · '+fmt(mapGroups)+' '+word(mapGroups,'снимок','снимка','снимков')+' на карте':
    fmt(files.length)+' файлов · '+fmt(files.filter(p=>p.mapped).length)+' с привязкой к карте · '+frames+' '+word(frames,'фрагмент','фрагмента','фрагментов')+' на '+files.filter(p=>p.children.length).length+' листах'
  events()
  sync()
}
start().catch(e=>{
  console.error(e)
  el('albumSummary').innerHTML='Не удалось загрузить опись. <a href="'+pageName+'">Повторить</a>'
})
