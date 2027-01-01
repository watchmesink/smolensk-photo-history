// The interval is inclusive. A photograph can be found through any overlapping year.
export const MIN = 1850, MAX = 1979
export const startId = 'P1102867'
export const periods = [[MIN,MAX,'Все годы'],[MIN,1940,'До войны'],[1941,1945,'1941–1945'],[1946,MAX,'После войны']]
export const origins = {p:'PastVu',a:'Сверх PastVu',m:'Музейные описания',r:'Архивные описания'}
export const books = {
  occupation:['Смоленск в оккупации','Амелин Ивочкин Трапезников','2015'],
  liberation:['В Смоленске освобождённом…','Смоленский музей заповедник','2008'],
  greetings:['Привет из Смоленска','Ивочкин Трапезников','2013'],
  return:['Возвращение в Смоленск','Ивочкин Трапезников','2015'],
  ethnography:['Смоленский этнографический альбом','Модестов','2000'],
  provincial:['Губернский город Смоленск','','2008–2009'],
  anniversary:['Смоленск 1100. Виды города','','1963'],
  photographers:['Фотографы Смоленщины 1858–1918 гг.','Балбышкин Степченков','2012']
}
export const initial = () => ({start:MIN,end:MAX,source:'',book:'',onlyImage:false,onlyDir:false,q:''})
export const fmt = n => new Intl.NumberFormat('ru-RU',{useGrouping:'always'}).format(n)
export const date = p => (p.inventory?'Дело ':'')+(p.from===p.to ? String(p.from) : p.from+'–'+p.to)
export const word = (n,one,two,many) => n%100>=11 && n%100<=14 ? many : n%10===1 ? one : n%10>=2 && n%10<=4 ? two : many
export const count = n => fmt(n)+' '+word(n,'снимок','снимка','снимков')
export const placeCount = n => fmt(n)+' '+word(n,'точка','точки','точек')
export const directions=['север','северо-северо-восток','северо-восток','востоко-северо-восток','восток','востоко-юго-восток','юго-восток','юго-юго-восток','юг','юго-юго-запад','юго-запад','западо-юго-запад','запад','западо-северо-запад','северо-запад','северо-северо-запад']
export const direction = p => p.deg===null ? '' : directions[Math.round(p.deg/22.5)%16]
export const norm = s => String(s||'').toLocaleLowerCase('ru').replace(/ё/g,'е').replace(/ѣ/g,'е').replace(/і/g,'и').replace(/ъ(?=[^а-я]|$)/gu,'').replace(/[^a-z0-9а-яäöüß]+/gu,' ').trim()
export const prettySource = p => p.source.startsWith('РГАКФД')?'РГАКФД':p.source.startsWith('Викисклад')?'Викисклад':p.source.startsWith('Aml')?'Альбом Aml':p.source.startsWith('Публичные альбомы')?'Одноклассники':p.source

const names = [
  ['большая советская','большой советской','большую советскую','большая благовещенская','верхне благовещенская','хауптштрассе','hauptstrasse','hauptstraße'],
  ['площадь победы','площади победы','площадь смирнова','площади смирнова','молоховская площадь','молоховской площади','комендантская площадь'],
  ['соборная гора','соборной гор','соборную гор','успенский собор','успенского собора','успенским собором','кафедральный собор'],
  ['колхозная площадь','колхозной площад','колхозную площадь','базарная площадь'],
  ['тенишевой','крупской'],
  ['соборная лестница','соборной лестниц','соборную лестниц'],
  ['вокзал','железнодорожная станция','железнодорожной станции'],
  ['крепостная стена','крепостной стен','крепостную стен','городская стена'],
  ['громовая башня','громовой башн','башня громовая'],
  ['блонье','блоньи','парк глинки'],
  ['днепр','днепра','днепром'],
  ['всех святых','всехсвятская','всехсвятск','всесвятская','всесвятск'],
  ['лопатинский сад','лопатинском саду','лопатинского сада','лопатинский парк'],
  ['смоленск восточный','smolensk ost','смоленск сортировочный'],
  ['дом специалистов','дома специалистов','домом специалистов'],
  ['ис20 113','ис 20 113','is20 113','is 20 113'],
]
const stems = s=>s.split(' ').map(w=>w.length>5?w.replace(/(ского|скими|скому|ая|ой|ою|ую|ые|ий|ый|ого|ым|ом|ов|ах|ые|ие|ам|ая|ея|а|е|у|ы|я|и)$/u,''):w)

export function unpack(raw) {
  const [id,origin,title,from,to,y,x,deg,grade,radius,url,source,locator,author,place,picture,flags,kind,scan,refs=[],editions=[],search='',credits=[],inventory,berlin,album,wartime=[],variants=[],archiveIds=[]]=raw
  const p={id,origin,title,from,to,lat:y/1e6,lon:x/1e6,deg,grade,radius,url,source,locator,author,place,picture,flags,kind,scan,refs,editions,credits,inventory,berlin,album,wartime,variants,archiveIds}
  const bookNames=editions.map(k=>books[k].slice(0,2).join(' ')).join(' ')
  const name=norm([title,place,search].join(' '))
  const aliases=names.filter(xs=>xs.some(x=>name.includes(x))).map(a=>a[0]).join(' ')
  p.shelf=[...(berlin?[berlin[1]]:[]),...(inventory?[inventory[0]]:origin==='m'?[locator]:[]),...credits.map(c=>c[2])].filter(Boolean).flatMap(s=>s.split(' · ')).map(norm)
  p.text=norm([title,place,search,p.shelf.join(' '),source,author,locator,aliases,id,bookNames,refs.join(' '),wartime.join(' '),archiveIds.join(' '),id.replace(/^(P|GK)/,''),scan?.[0]].join(' '))
  p.name=name
  return p
}

export function linkTo(p, mode='view') {
  if(!p?.picture)return ''
  if(p.origin==='p') return 'https://img.pastvu.com/'+({thumb:'h',view:'d',full:'a'}[mode]||'d')+'/'+p.picture
  return p.picture[mode==='thumb'?1:0]
}

export function distance(a,b) {
  const north=(a.lat-b.lat)*111320, east=(a.lon-b.lon)*111320*Math.cos((a.lat+b.lat)*Math.PI/360)
  return Math.round(Math.hypot(north,east))
}
export const meters = n => n<1000 ? n+' м' : (n/1000).toFixed(1).replace('.',',')+' км'

export function filter(rows,f) {
  const q = norm(f.q)
  const id = /^(?:[bdtu]\d{2} \d{3}|[a-z]{0,6}\d{4,}[a-z]?|arc [a-z0-9]+(?: [a-z0-9]+)+)$/i.test(q) ? q : ''
  const idMatch = p => p.id.toLowerCase().replaceAll('-',' ')===id || 'p'+id===p.id.toLowerCase() ||
    p.archiveIds?.some(v=>norm(v)===id) || p.wartime?.some(v=>v.toLowerCase()===id) || p.refs.some(ref=>ref.toLowerCase()===id||/^\d+$/.test(id)&&['P','O','C'].includes(ref[0])&&ref.slice(1)===id) ||
    ['O','C'].includes(p.id[0])&&p.id.slice(1)===id ||
    /^\d{5,}$/.test(id) && (p.id.startsWith('ARC-') && p.id.split('-').includes(id) ||
      p.text.includes('сообщение '+id+' ')) ||
    p.origin==='m'&&('gk'+id===p.id.toLowerCase() || p.scan?.[0]===id) ||
    p.berlin && (id===p.berlin[0]||id===p.berlin[1]) ||
    p.inventory && (id===p.inventory[1]||id===p.inventory[2]||id==='gk'+p.inventory[1]) ||
    p.credits.some(([code,reg])=>code===id || reg===id || 'gk'+code===id)
  const byYear = /^(?:18|19)\d\d$/.test(q) && +q>=MIN && +q<=MAX
  const shelf=/^(?:сом|смз кп|гнима (?:нф )?оф|гим|гцмсир гик|гми спб|ммг к|ммкп|виэм кп) \d+(?: \d+[а-я]?)?$/.test(q)
  const petersburg=/^(?:гми спб (?:инв )?)?xii(?: (\d+)(?: ф)?)?$/.exec(q)
  const leaf = /^(гнима оф \d+ \d+) (?:л|лист) (\d+)$/.exec(q)
  const query = names.find(arr=>arr.includes(q))?.[0] || q
  const words = stems(query).filter(w=>w && !['ул','д','дом','г','пл','улицы','улица','на'].includes(w))
  const visible = rows.filter(p=>{
    if(p.to<f.start||p.from>f.end||f.book && !p.editions.includes(f.book)||f.source && f.source!==p.origin||f.onlyDir && p.deg===null||f.onlyImage&&!p.picture)return false
    if(!q)return true
    if(q==='собрание smolensk')return !!p.archiveIds?.length
    if(q==='военный альбом aml')return !!p.wartime?.length
    if(byYear)return p.from<=+q && p.to>=+q
    if(petersburg)return p.shelf.some(s=>s.includes('гми спб инв xii '+(petersburg[1]?petersburg[1]+' ф':'')))
    if(leaf)return p.shelf.includes(leaf[1]) && p.inventory?.[3].includes(+leaf[2])
    if(/^208427 \d+$/.test(q))return p.shelf.includes(q)
    if(shelf)return p.shelf.some(s=>s===q||s.startsWith(q+' '))
    if(id)return idMatch(p)||(/^\d{5,}$/.test(q)&&p.shelf.some(s=>s.split(' ').at(-2)===q))
    return (words.length?words:[q]).every(w=>/^\d+$/.test(w)?p.text.split(' ').includes(w):p.text.includes(w))
  })
  if(q) {
    const score=p=>(p.name===q?90:p.name.startsWith(q)?55:p.name.includes(q)?36:p.text.includes(q)?12:0)+(p.picture?10:0)+(p.from===+q&&p.to===+q?8:0)
    visible.sort((a,b)=>score(b)-score(a))
  }
  return visible
}

export function nearby(rows,p,n=6) {
  return rows.filter(r=>r.id!==p.id).map(r=>[r,distance(p,r)])
    .sort(([a,x],[b,y])=>x-y || Number(!!b.picture)-Number(!!a.picture) || a.from-b.from)
    .slice(0,n)
}

// Each record contributes one unit spread over its possible exposure years.
export function distribution(items) {
  const years=Array(MAX-MIN+1).fill(0)
  for(const p of items) {
    for(let i=p.from;i<=p.to;i++)years[i-MIN]+=1/(p.to-p.from+1)
  }
  return years
}

export function decodeState(q) {
  const u=new URLSearchParams(q)
  const f=initial()
  const clamp=(n,lo,hi,d)=>n!==null && n!=='' && Number.isFinite(+n)?Math.max(lo,Math.min(hi,+n)):d
  f.start=Math.round(clamp(u.get('from'),MIN,MAX,MIN))
  f.end=Math.round(clamp(u.get('to'),f.start,MAX,MAX))
  if(Object.hasOwn(origins,u.get('source')))f.source=u.get('source')
  if(Object.hasOwn(books,u.get('book'))){f.book=u.get('book');f.source='p'}
  f.onlyImage=u.get('photo')==='1'
  f.onlyDir=u.get('dir')==='1'
  f.q=(u.get('q')||'').trim().slice(0,100)
  const id=u.get('id')||startId
  const view=u.get('view')==='gallery'?'gallery':'map'
  const pos=(u.get('map')||'').split(',')
  const center=pos.length===3&&pos.every(v=>Number.isFinite(+v))?
    [clamp(pos[0],54.718,54.844,54.787),clamp(pos[1],31.803,32.161,32.05),Math.round(clamp(pos[2],11,20,15))]:null
  return {f,id,view,center}
}

export function encodeState(f,id,view,center) {
  const u=new URLSearchParams()
  if(id)u.set('id',id)
  if(f.start!==MIN)u.set('from',f.start)
  if(f.end!==MAX)u.set('to',f.end)
  if(f.book)u.set('book',f.book)
  else if(f.source)u.set('source',f.source)
  if(f.onlyDir)u.set('dir','1')
  if(f.onlyImage)u.set('photo','1')
  if(f.q)u.set('q',f.q)
  if(view==='gallery')u.set('view',view)
  if(center)u.set('map',center.map((v,i)=>i===2?Math.round(v):v.toFixed(6)).join(','))
  return u.toString()
}
