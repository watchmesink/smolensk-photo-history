import {unpack,filter,distribution,date,startId,periods,origins,books,initial,MIN,MAX,
        linkTo,count,nearby,meters,encodeState,decodeState,fmt,placeCount,word} from './model.js'
import {viewerPrints} from './album-model.js'
import {asAerial} from './aerial.js'
import {startMap} from './map.js'
import {load} from './load.js'
import {icon,hydrateIcons} from './icons.js'
import {esc,smallCard,panel,moreInfo,preview,viewSource} from './cards.js'

const el=id=>document.getElementById(id)
const one=s=>document.querySelector(s)
const all=s=>[...document.querySelectorAll(s)]
const mobile=()=>window.matchMedia('(max-width:760px)').matches
const files=__FILES__
const selectedIds=['P1102867','P165658','P162092','P1148142','P1200047','C96147107','P170827','P1090839','R42174','P938675','P1532756','P1490973','P250254']
const keyPhoto=p=>selectedIds.includes(p.id)?selectedIds.indexOf(p.id):selectedIds.length+(!p.picture?4:['m','r'].includes(p.origin)?3:p.origin==='p'?1:0)
let atlas, rows=[], found=[], active, list, camera, meta={}, points, extra, sorted
let {f,id:requested,view,center}=decodeState(location.search)
let stack=null, drawer=false, hidden=false, sequence=[], toastTimer, pending, page=0, searchIndex=-1, filterDraft
const pc=n=>100*(n-MIN)/(MAX-MIN)+'%'
const nearestToCenter=p=>{
  const [lat,lon]=camera.getView()
  return Math.hypot((p.lat-lat)*1.75,p.lon-lon)
}

function toast(t) {
  clearTimeout(toastTimer)
  el('toast').textContent=t
  el('toast').hidden=false
  toastTimer=setTimeout(()=>{el('toast').hidden=true},2800)
}

function replaceURL(push=false) {
  if(!camera)return
  const qs=encodeState(f,active?.area?.id||active?.id,view,camera.getView())
  const path=location.pathname+(qs?'?'+qs:'')
  if(path!==location.pathname+location.search) history[push?'pushState':'replaceState']({},'',path)
}
async function copy(text,note) {
  try {
    await navigator.clipboard.writeText(text)
    toast(note)
  } catch {
    const field=document.createElement('textarea')
    field.value=text;field.style.cssText='position:fixed;top:0;left:-1000px'
    document.body.append(field);field.select()
    const ok=document.execCommand('copy');field.remove()
    if(ok)toast(note)
    else window.prompt('Скопируйте текст',text)
  }
}

function updateTitle() {
  document.title=view==='gallery'&&f.book?books[f.book][0]+' · Фотоатлас Смоленска':active?active.title+' · '+date(active)+' · Смоленск':'Смоленск · Фотоатлас 1850–1979'
}
function select(p,options={}) {
  if(!p)return
  const {focus=true,zoom=false,open=true,push=true}=options
  if(!stack?.includes(p))stack=null
  hidden=false
  active=p
  if(view==='gallery')changeView('map',false)
  el('timeline').classList.remove('timeOpen')
  el('timeMobile').setAttribute('aria-expanded','false')
  if(mobile())drawer=open
  renderPanel()
  camera.set(found,p)
  if(focus)camera.locate(p,zoom)
  else camera.ensure(p)
  hideSearch()
  updateTitle()
  replaceURL(push)
  el('sr').textContent=p.title+', '+date(p)
}

function renderPanel() {
  const show=active&&view==='map'&&!hidden
  el('panel').hidden=!show
  el('openPanel').hidden=!(hidden&&active&&view==='map')
  el('panel').classList.toggle('expanded',drawer)
  document.body.classList.toggle('panelOpen',!!show)
  document.body.classList.toggle('drawerOpen',!!show&&drawer)
  el('togglePanel').setAttribute('aria-expanded',String(drawer))
  el('togglePanel').setAttribute('aria-label',drawer?'Свернуть карточку':'Развернуть карточку')
  const root=el('panelScroll')
  if(!show){root.replaceChildren();return}
  if(stack){
    root.innerHTML='<div class="stackHead"><span><strong>'+count(stack.length)+'</strong><small>В этом месте</small></span><button aria-label="Закрыть список" data-hide class="plain">'+icon('close')+'</button></div><div class="stackRows">'+stack.map(p=>smallCard(p)).join('')+'</div>'
    el('panel').classList.add('inStack')
  }else{
    el('panel').classList.remove('inStack')
    root.innerHTML=panel(active,found,meta[active.id],null)
  }
  root.scrollTop=0
}
function changeDrawer(value) {
  drawer=value
  if(!value&&stack){stack=null;renderPanel()}
  el('panel').classList.toggle('expanded',value)
  document.body.classList.toggle('drawerOpen',value&&!el('panel').hidden)
  el('togglePanel').setAttribute('aria-expanded',String(value))
  el('togglePanel').setAttribute('aria-label',value?'Свернуть карточку':'Развернуть карточку')
  if(!value)el('panelScroll').scrollTop=0
}
function closePanel() {
  if(stack){stack=null;renderPanel();return}
  if(mobile()&&drawer){changeDrawer(false);return}
  hidden=true
  renderPanel()
  requestAnimationFrame(()=>camera.resize())
}
function openStack(items) {
  stack=items.slice().sort((a,b)=>a.from-b.from||Number(!!b.picture)-Number(!!a.picture))
  list=stack
  hidden=false
  drawer=mobile()
  renderPanel()
}
function neighborhood() {
  const target=el('allNear')
  if(!target)return
  target.hidden=!target.hidden
  if(!target.hidden){
    const hits=nearby(found,active,30)
    target.innerHTML=hits.map(([p,d])=>smallCard(p,'row',meters(d))).join('')
    target.scrollIntoView({block:'start',behavior:'smooth'})
  }
}
function step(n) {
  if(!active)return
  const full=el('viewer').open
  let seq=list?.includes(active)&&list.length>1?list:found
  if(full)seq=seq.filter(p=>p.picture||active.scan&&p.scan)
  const i=seq.indexOf(active)
  if(seq.length<2)return
  const p=seq[(i+n+seq.length)%seq.length]
  stack=null
  select(p,{push:false})
  if(full)lightbox()
}

function lightbox() {
  if(!active?.picture&&!active?.scan)return
  const box=el('viewer')
  el('viewerLabel').textContent=date(active)+' · '+active.title
  const options=viewerPrints(active)
  const select=el('choosePrint')
  el('viewPrints').hidden=!options.length
  select.replaceChildren(...options.map((v,i)=>new Option(v.text,String(i))))
  select.onchange=()=>showPrint({...active,picture:options[select.selectedIndex].picture})
  showPrint(active)
  if(!box.open)box.showModal()
}
function showPrint(p){
  el('viewerSource').innerHTML=viewSource(p)
  const stage=el('viewStage')
  stage.innerHTML=preview(p,true)
  const pic=stage.querySelector('img')
  const file=el('openSourceImage')
  file.hidden=true
  file.removeAttribute('href')
  const dimensions=()=>{
    if(!pic.naturalWidth||!pic.naturalHeight||!pic.isConnected)return
    const size=pic.naturalWidth+' × '+pic.naturalHeight
    file.href=pic.currentSrc||pic.src
    file.innerHTML=size+' '+icon('out',14)
    file.setAttribute('aria-label','Открыть файл в новой вкладке, '+size+' пикселей')
    file.hidden=false
    stage.style.setProperty('--nativeWidth',pic.naturalWidth+'px')
    stage.style.setProperty('--nativeHeight',pic.naturalHeight+'px')
  }
  stage.style.removeProperty('--nativeWidth')
  stage.style.removeProperty('--nativeHeight')
  pic.addEventListener('load',dimensions,{once:true})
  if(pic.complete)dimensions()
  const progress=stage.querySelector('.waitingPhoto')
  if(progress) {
    const timer=setTimeout(()=>{
      if(pic.isConnected && !pic.complete) {
        handleImageFailure({target:pic})
        pic.removeAttribute('src')
      }
    },15000)
    const stop=()=>{clearTimeout(timer);progress.remove()}
    pic.addEventListener('load',stop,{once:true})
    pic.addEventListener('error',stop,{once:true})
    if(pic.complete)stop()
  }
  setZoom(false)
  stage.scrollLeft=0
  stage.scrollTop=0
}
function setZoom(zoom,px=0.5,py=0.5) {
  const stage=el('viewStage')
  stage.classList.toggle('magnify',zoom)
  el('viewerZoom').innerHTML=icon(zoom?'minus':'plus')
  el('viewerZoom').setAttribute('aria-label',zoom?'Уменьшить фотографию':'Увеличить фотографию')
  if(zoom)requestAnimationFrame(()=>{
    stage.scrollLeft=stage.scrollWidth*px-stage.clientWidth/2
    stage.scrollTop=stage.scrollHeight*py-stage.clientHeight/2
  })
}
function handleImageFailure(e) {
  const pic=e.target
  if(pic.tagName!=='IMG')return
  const p=points?.get(pic.dataset.id)
  if(p&&pic.closest('#viewStage')&&linkTo(p)!==linkTo(p,'full')&&!pic.dataset.retried){
    pic.dataset.retried='1';pic.src=linkTo(p);return
  }
  if(pic.classList.contains('shot')){pic.remove();return}
  const frame=pic.closest('.hero,.viewerImage')
  if(frame){frame.querySelector('.waitingPhoto')?.remove();frame.classList.add('failed');pic.remove()}
}
document.addEventListener('error',handleImageFailure,true)

function changeView(name,push=true) {
  view=name
  const gallery=name==='gallery'
  document.body.classList.toggle('galleryOpen',gallery)
  el('mapShell').hidden=gallery
  el('gallery').hidden=!gallery
  el('galleryView').setAttribute('aria-pressed',String(gallery))
  el('mapView').setAttribute('aria-pressed',String(!gallery))
  hideSearch()
  if(gallery){
    stack=null;drawer=false
    resetGallery()
  } else {
    requestAnimationFrame(()=>{
      camera.resize()
      if(active)camera.ensure(active)
    })
  }
  renderPanel()
  replaceURL(push)
}
function resetGallery() {
  el('gallery').scrollTop=0
  el('galleryGrid').replaceChildren()
  page=0
  sorted=[...found]
  if(el('sort').value==='old')sorted.sort((a,b)=>a.from-b.from||a.to-b.to)
  else if(el('sort').value==='new')sorted.sort((a,b)=>b.to-a.to||b.from-a.from)
  else if(!f.q)sorted.sort((a,b)=>keyPhoto(a)-keyPhoto(b))
  one('.galleryHead h1').textContent=f.book?books[f.book][0]:'Галерея'
  el('galleryCount').textContent=count(found.length)+(f.book?' · Издание указано на PastVu':'')+(f.start!==MIN||f.end!==MAX||!f.book?' · '+f.start+'–'+f.end:'')
  showMore()
}
function showMore() {
  const start=page*36
  const chunk=sorted.slice(start,start+36)
  if(!sorted.length)el('galleryGrid').innerHTML='<p>Снимков не нашлось. Попробуйте другой запрос.</p>'
  el('galleryGrid').insertAdjacentHTML('beforeend',chunk.map(p=>smallCard(p,'galleryCard')).join(''))
  page++
  el('showMore').hidden=page*36>=sorted.length
}

function drawTimeline() {
  const dist=distribution(rows)
  const height=Math.log1p(Math.max(...dist))
  one('.bars').innerHTML=dist.map((n,i)=>'<i style="height:'+Math.max(3,98*Math.log1p(n)/height)+'%" title="'+(MIN+i)+'"></i>').join('')
  one('.ruler').innerHTML=[1850,1870,1890,1910,1930,1950,1970,1979].map(n=>'<span style="left:'+pc(n)+'">'+n+'</span>').join('')
  for(const name of ['presets','galleryPeriods'])el(name).innerHTML=periods.map((t,i)=>'<button data-period="'+i+'">'+t[2]+'</button>').join('')
}
function showDates(first,last) {
  el('timeline').style.setProperty('--first',pc(first))
  el('timeline').style.setProperty('--last',pc(last))
  el('since').value=first
  el('until').value=last
  el('since').style.zIndex=first===MAX?'4':'2'
  el('range').textContent=first===last?String(first):first+'–'+last
  el('since').setAttribute('aria-valuemax',last)
  el('until').setAttribute('aria-valuemin',first)
  all('[data-period]').forEach(btn=>{
    const [a,b]=periods[+btn.dataset.period]
    btn.setAttribute('aria-pressed',String(a===first&&b===last))
  })
  one('#timeMobile span').textContent=first===MIN&&last===MAX?'Все годы':el('range').textContent
}
function inputDates(e,finish=false) {
  let a=+el('since').value,b=+el('until').value
  if(a>b){if(e.target.id==='since')a=b;else b=a}
  showDates(a,b)
  clearTimeout(pending)
  const run=()=>{f.start=a;f.end=b;refresh({look:'keep'})}
  if(finish)run();else pending=setTimeout(run,120)
}

function refresh({look='keep',first=false,silent=false}={}) {
  stack=null;list=null
  found=filter(rows,f)
  if(first||!found.includes(active)){
    active=found[0]
    if(!f.q&&look==='keep'&&camera&&found.length) {
      let best=Infinity
      for(const p of found){
        const score=nearestToCenter(p)+(p.picture?0:.1)+(p.deg!==null?0:.002)
        if(score<best){best=score;active=p}
      }
    }
  }
  if(!active)drawer=false
  if(look!=='none'&&active)hidden=false
  const extraFilters=[f.source, f.onlyDir, f.onlyImage, f.start!==MIN||f.end!==MAX].filter(Boolean).length
  one('#filterButton i').hidden=!extraFilters
  one('#filterButton i').textContent=extraFilters
  el('resetMap').hidden=!(extraFilters||f.q)
  el('clearQuery').hidden=!f.q
  one('#searchBox kbd').hidden=!!f.q
  one('.noResults').hidden=!!found.length
  one('#mapCount span').textContent=placeCount(found.length)
  el('mapCount').disabled=!found.length
  el('query').value=f.q
  showDates(f.start,f.end)
  renderPanel()
  camera.set(found,active)
  if(view==='gallery')resetGallery()
  else if(found.length){
    if(look==='fit')camera.fit(found)
    else if(look==='single')camera.locate(active,true)
    else if(look==='keep')camera.ensure(active)
  }
  updateTitle()
  el('sr').textContent=count(found.length)
  if(!silent)replaceURL()
}
function reset() {
  f=initial();drawer=false;hidden=false;stack=null;list=null
  active=points.get(startId)||rows[0]
  hideSearch()
  refresh({look:'none'})
  camera.center([54.7861,32.0491,15])
  replaceURL()
}
function filterForm() {
  filterDraft={...f}
  const choices={'':'Все источники',...origins}
  el('sources').innerHTML=Object.entries(choices).map(([v,n])=>{
    const k=v?rows.filter(p=>p.origin===v).length:rows.length
    return '<label class="choice"><input type="radio" name="source" value="'+v+'" '+(f.source===v?'checked':'')+'>'+n+'<span>'+fmt(k)+'</span></label>'
  }).join('')
  el('book').innerHTML='<option value="">Все издания</option>'+Object.entries(books).map(([k,[title]])=>{
    const n=rows.filter(p=>p.editions.includes(k)).length
    return '<option value="'+k+'">'+esc(title)+' · '+fmt(n)+'</option>'
  }).join('')
  el('book').value=f.book
  el('dateA').value=f.start;el('dateB').value=f.end
  el('withImage').checked=f.onlyImage;el('withDir').checked=f.onlyDir
  updateFilters()
  el('filters').showModal()
}
function updateFilters(e) {
  if(e?.target?.id==='book'){
    one('[name=source][value="'+(el('book').value?'p':'')+'"]').checked=true
  }else if(e?.target?.name==='source' && e.target.value!=='p')el('book').value=''
  const start=el('dateA').valueAsNumber,end=el('dateB').valueAsNumber
  const valid=Number.isInteger(start)&&Number.isInteger(end)&&start>=MIN&&end<=MAX&&start<=end
  one('.invalid').hidden=valid
  one('.invalid').textContent='Укажите годы от 1850 до 1979 в хронологическом порядке.'
  el('apply').disabled=!valid
  if(!valid){el('apply').textContent='Указать годы';return}
  filterDraft={q:f.q,start,end,book:el('book').value,source:one('[name=source]:checked').value,onlyDir:el('withDir').checked,onlyImage:el('withImage').checked}
  const n=filter(rows,filterDraft).length
  el('apply').textContent=n?'Показать · '+fmt(n):'Показать результат'
}
function searchList() {
  const q=el('query').value.trim()
  const hits=q?filter(rows,{...f,q}):filter(rows,{...f,q:''}).filter(p=>selectedIds.includes(p.id))
  const picks=hits.slice(0,7)
  el('searchCount').textContent=q?'Найдено · '+fmt(hits.length):'С чего начать'
  one('#searchBox kbd').hidden=!!q
  el('clearQuery').hidden=!q&&!f.q
  el('suggestList').innerHTML=picks.length?picks.map(p=>smallCard(p)).join(''):
    '<p class="hint">Попробуйте другое название или сбросьте фильтры.</p>'
  el('allResults').textContent=q&&hits.length?'Показать все · '+fmt(hits.length):hits.length?'Открыть галерею':'Сбросить фильтры'
  el('suggest').hidden=false
  el('query').setAttribute('aria-expanded','true')
  searchIndex=-1
}
function hideSearch(){
  el('suggest').hidden=true
  el('query').setAttribute('aria-expanded','false')
  el('query').value=f.q
  el('clearQuery').hidden=!f.q
  one('#searchBox kbd').hidden=!!f.q
  searchIndex=-1
}
function submitSearch(single=false) {
  const q=el('query').value.trim()
  if(!q){hideSearch();changeView('gallery');return}
  let next={...f,q}
  const hit=atlas.alternate[q.toUpperCase()]||atlas.alternate['P'+q]
  if(hit)next.q=hit
  f=next;el('query').blur();hideSearch()
  refresh({look:single||filter(rows,next).length===1?'single':'fit',first:true})
}
function initEvents() {
  el('query').addEventListener('focus',searchList)
  el('query').addEventListener('input',searchList)
  el('query').addEventListener('keydown',e=>{
    if(e.key==='Escape'){hideSearch();el('query').blur();e.stopPropagation();return}
    const options=all('#suggestList button')
    if(e.key==='Enter'){
      e.preventDefault()
      if(searchIndex>=0&&options[searchIndex])options[searchIndex].click()
      else submitSearch()
    }
    if(['ArrowDown','ArrowUp'].includes(e.key)&&options.length){
      e.preventDefault()
      searchIndex=(searchIndex+(e.key==='ArrowDown'?1:-1)+options.length)%options.length
      options.forEach((b,i)=>b.classList.toggle('highlight',searchIndex===i))
      options[searchIndex].scrollIntoView({block:'nearest'})
    }
  })
  el('allResults').onclick=()=>{
    if(!one('#suggestList button'))reset()
    else submitSearch()
  }
  el('hideSearch').onclick=hideSearch
  el('clearQuery').onclick=()=>{f.q='';hideSearch();refresh()}
  el('galleryView').onclick=()=>changeView('gallery')
  el('mapView').onclick=()=>changeView('map')
  el('sort').onchange=resetGallery
  el('showMore').onclick=showMore
  el('aboutButton').onclick=()=>el('about').showModal()
  el('filterButton').onclick=filterForm
  one('#filters form').oninput=updateFilters
  one('#filters form').onsubmit=e=>{
    e.preventDefault()
    if(el('apply').disabled)return
    f=filterDraft;el('filters').close();drawer=false;refresh()
  }
  el('resetFilter').onclick=()=>{
    el('dateA').value=MIN;el('dateB').value=MAX
    one('[name=source][value=""]').checked=true
    el('book').value=''
    el('withDir').checked=el('withImage').checked=false
    updateFilters()
  }
  el('timeMobile').onclick=()=>{
    const show=el('timeline').classList.toggle('timeOpen')
    el('timeMobile').setAttribute('aria-expanded',String(show))
  }
  for(const name of ['since','until']){
    el(name).oninput=e=>inputDates(e)
    el(name).onchange=e=>inputDates(e,true)
  }
  el('togglePanel').onclick=()=>changeDrawer(!drawer)
  let swipe=0
  el('drawerHandle').addEventListener('touchstart',e=>{swipe=e.touches[0].clientY},{passive:true})
  el('drawerHandle').addEventListener('touchend',e=>{
    const d=e.changedTouches[0].clientY-swipe
    if(Math.abs(d)>18)changeDrawer(d<0)
  },{passive:true})
  el('openPanel').onclick=()=>{hidden=false;drawer=mobile();renderPanel();requestAnimationFrame(()=>camera.ensure(active))}
  el('viewerZoom').onclick=()=>setZoom(!el('viewStage').classList.contains('magnify'))
  el('viewer').onclose=()=>el('viewStage').replaceChildren()
  el('viewStage').onclick=e=>{
    if(e.target.tagName!=='IMG')return
    const box=e.target.getBoundingClientRect()
    setZoom(!el('viewStage').classList.contains('magnify'),(e.clientX-box.x)/box.width,(e.clientY-box.y)/box.height)
  }
  let drag=null
  el('viewStage').onpointerdown=e=>{
    if(e.pointerType!=='mouse'||!el('viewStage').classList.contains('magnify'))return
    drag=[e.clientX,e.clientY,el('viewStage').scrollLeft,el('viewStage').scrollTop]
    e.preventDefault()
  }
  window.addEventListener('pointermove',e=>{
    if(!drag||!e.buttons)return
    const dx=e.clientX-drag[0],dy=e.clientY-drag[1]
    if(Math.hypot(dx,dy)>3)drag[4]=true
    el('viewStage').scrollLeft=drag[2]-dx;el('viewStage').scrollTop=drag[3]-dy
  })
  window.addEventListener('pointerup',()=>{setTimeout(()=>drag=null,0)})
  el('viewStage').addEventListener('click',e=>{if(drag?.[4])e.stopImmediatePropagation()},true)
  document.addEventListener('pointerdown',e=>{
    if(!el('suggest').hidden&&!e.target.closest('#findArea'))hideSearch()
    if(!e.target.closest('#timeMobile,#timeline')&&mobile()){
      el('timeline').classList.remove('timeOpen')
      el('timeMobile').setAttribute('aria-expanded','false')
    }
    if(e.target.tagName==='DIALOG'&&e.target.id!=='viewer'){
      const b=e.target.getBoundingClientRect()
      if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)e.target.close()
    }
  })
  document.addEventListener('click',e=>{
    const btn=e.target.closest('button')
    if(!btn)return
    const d=btn.dataset
    if('close'in d)btn.closest('dialog')?.close()
    else if('reset'in d)reset()
    else if('period'in d){
      clearTimeout(pending)
      const [a,b]=periods[+d.period]
      f.start=a;f.end=b
      refresh()
    }else if('photo'in d){
      const inMenu=!!btn.closest('#suggest')
      const inGallery=!!btn.closest('#galleryGrid')
      const p=points.get(d.photo)
      if(!p)return
      if(inGallery) list=sorted
      if(inMenu) {
        el('query').blur()
        f.q=''
        hideSearch()
        refresh({look:'none',silent:true})
        list=found
      }
      stack=null
      select(p,{zoom:inMenu||inGallery})
    }else if('openDrawer'in d)changeDrawer(true)
    else if('step'in d)step(+d.step)
    else if('open'in d)lightbox()
    else if('share'in d){
      const u=new URL(location.href)
      u.search=new URLSearchParams({id:active.area?.id||active.id})
      copy(u.href,'Ссылка на снимок скопирована')
    }else if('coords'in d)copy(d.coords,'Координаты скопированы')
    else if('near'in d)neighborhood()
    else if('hide'in d)closePanel()
  })
  document.addEventListener('keydown',e=>{
    if(el('filters').open||el('about').open||e.target.matches('input,textarea,select')||e.ctrlKey||e.altKey||e.metaKey)return
    if(e.key==='Escape'){
      if(!el('viewer').open){
        if(!el('suggest').hidden)hideSearch()
        else if(el('timeline').classList.contains('timeOpen'))el('timeMobile').click()
        else if(view==='gallery')changeView('map')
        else closePanel()
      }
    } else if(e.key==='/'&&!el('viewer').open){e.preventDefault();el('query').focus();el('query').select()}
    else if(view==='map'&&(e.key==='ArrowLeft'||e.key==='ArrowRight')&&(!e.target.closest('#map')||el('viewer').open)){
      e.preventDefault();step(e.key==='ArrowLeft'?-1:1)
    }
  })
  window.onpopstate=()=>{
    for(const d of all('dialog[open]'))d.close()
    const saved=decodeState(location.search)
    f=saved.f;active=points.get(saved.id)||points.get(atlas.alternate[saved.id])
    view=saved.view
    drawer=false;hidden=false
    refresh({look:'none',silent:true})
    if(saved.center)camera.center(saved.center)
    else if(active)camera.locate(active)
    changeView(saved.view,false)
  }
}

async function start(){
  hydrateIcons()
  const [book,city]=await Promise.all([load(files.atlas),load(files.city)])
  atlas=book
  rows=atlas.records.map(unpack).map(p=>asAerial(p,atlas.frames,requested))
  rows.sort((a,b)=>keyPhoto(a)-keyPhoto(b)||a.from-b.from||a.id.localeCompare(b.id))
  points=new Map(rows.map(p=>[p.id,p]))
  const q=location.search
  const explicit=new URLSearchParams(q).has('id')
  active=points.get(requested)||points.get(atlas.alternate[requested])||points.get(startId)
  if(explicit&&active?.id===startId&&requested!==startId&&!atlas.alternate[requested])toast('Такой записи нет в текущей версии')
  if(!center&&explicit&&active&&!active.area)center=[active.lat-.00045,active.lon,16]
  camera=startMap(city,{
    moved:()=>replaceURL(),
    select(p){list=null;select(p,{focus:false})},
    stack:openStack,
    empty(){if(mobile()&&drawer)changeDrawer(false); if(stack){stack=null;renderPanel()}}
  },center)
  el('loading').hidden=true
  drawTimeline()
  const s=book.summary
  el('totals').textContent=fmt(s.groups)+' записей после группировки известных повторов. Из них '+fmt(s.pastvu)+' с PastVu, '+fmt(s.additions)+' сверх PastVu, '+fmt(s.museum)+' по музейным и '+fmt(s.archive)+' по архивным описаниям. У '+fmt(s.photos)+' записей есть ссылки для просмотра. Снимки, определённые по описаниям, могут повторять известные кадры.'
  initEvents()
  if(f.q&&!explicit)active=null
  if(mobile()&&explicit&&!active?.area)drawer=true
  refresh({look:center?'none':f.q?'fit':'keep',silent:true})
  if(explicit&&active?.area&&!center&&view==='map')camera.locate(active,true)
  if(view==='gallery')changeView('gallery',false)
  load(files.houses).then(data=>camera.installHouses(data)).catch(()=>toast('Не удалось загрузить контуры зданий'))
  load(files.details).then(data=>{
    meta=data
    const info=el('moreInfo')
    if(info&&active){
      const visible=!!info.querySelector('details[open]')
      info.innerHTML=moreInfo(active,meta[active.id])
      if(visible)info.querySelector('details').open=true
    }
  }).catch(()=>toast('Подробные описания временно недоступны'))
}
start().catch(e=>{
  console.error(e)
  el('loading').hidden=false
  el('loading').innerHTML='<p>Не удалось загрузить фотоатлас. Проверьте соединение.</p><a class="action" href="">Попробовать снова</a>'
})
