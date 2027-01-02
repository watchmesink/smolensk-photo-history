import {archivePage} from './archive-model.js'
import {linkTo, books, date, prettySource, nearby, meters, direction, count} from './model.js'
import {icon} from './icons.js'
import {label,part} from './album-model.js'

const entities={'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}
export const esc=s=>String(s??'').replace(/[&<>"']/g,c=>entities[c])
export const external=(url,body,cls='')=>'<a class="'+cls+'" href="'+esc(url)+'" target="_blank" rel="noopener noreferrer">'+body+'</a>'
export const button=(label,kind,action,cls='plain',more='')=>'<button class="'+cls+'" '+action+' aria-label="'+esc(label)+'" title="'+esc(label)+'" '+more+'>'+icon(kind)+'</button>'

export function shot(p,mode='thumb',lazy=true) {
  const view=linkTo(p,mode)
  const placeholder='<span class="blankPic">'+icon(p.origin==='m'?'book':'image',24)+'</span>'
  return view ? placeholder+'<img class="shot" src="'+esc(view)+'" '+(lazy?'loading="lazy"':'fetchpriority="high"')+' alt="'+esc(p.title)+'" decoding="async" referrerpolicy="no-referrer">' : placeholder
}

function credit(p) {
  if(!p.picture||p.origin==='p')return ''
  const [, , url,license,licenseUrl,provider]=p.picture
  if(p.archiveIds?.some(id=>archivePage(id)===url))return ''
  const tag=provider || (url.includes('wikimedia.org')?'Викисклад':'РГАКФД')
  const details=[p.url!==url && external(url,'Фото · '+esc(tag)),license && (licenseUrl?external(licenseUrl,esc(license)):esc(license))]
    .filter(Boolean)
  return details.length?'<div class="rights">'+details.join(' · ')+'</div>':''
}

export function preview(p,large=false) {
  const attempt=!!(p.scan&&large&&!p.picture)
  const msg=p.origin==='r'?'Фотография в архиве':p.origin==='m'?'Описание из музейного каталога':'Снимок у источника'
  const link=external(p.url,(p.origin==='m'?'Открыть карточку':'Открыть источник')+icon('out',16),'toSource')
  const fallback='<div class="coverNote">'+icon(p.origin==='m'?'book':'image',32)+'<b>'+(attempt?'Госкаталог не ответил или ссылка изменилась':p.picture?'Источник не отдал изображение':msg)+'</b>'+
    (!p.picture && p.locator?'<span>'+esc(p.locator)+'</span>':'')+link+'</div>'
  if(p.scan&&!large&&!p.picture)return '<div class="missing"><div class="coverNote">'+icon('book',32)+
    '<b>'+esc(p.locator)+'</b><span>Госкаталог № '+esc(p.scan[0])+'</span>'+
    '<button data-open class="toSource">'+icon('expand',16)+' Запросить снимок</button>'+
    '<span>По ссылке из описи 2021 года. Снимок может быть недоступен.</span>'+
    external(p.url,'Карточка музея '+icon('out',14),'museumLink')+'</div></div>'
  if(!p.picture&&!attempt)return '<div class="missing">'+fallback+'</div>'
  const cover=large?'full':'view'
  const src=attempt?'https://goskatalog.ru/muzfo-imaginator/rest/images/original/'+p.scan[1]:linkTo(p,cover)
  const html='<img alt="'+esc(p.title)+'" src="'+esc(src)+'" class="feature" data-id="'+esc(p.id)+'" fetchpriority="high" referrerpolicy="no-referrer" decoding="async">'
  const progress=attempt?'<div role="status" class="waitingPhoto">Запрашиваем снимок у Госкаталога…</div>':''
  if(large)return '<div class="viewerImage">'+html+progress+fallback+'</div>'
  return '<div class="hero"><button class="heroButton" data-open aria-label="Рассмотреть фотографию">'+html+'<span class="enlarge">'+icon('expand',18)+'</span></button>'+fallback+'</div>'
}

export function smallCard(p,mode='row',detail='') {
  const title=esc(p.title)
  return '<button class="card '+mode+'" data-photo="'+esc(p.id)+'" title="'+title+'" aria-label="'+esc(date(p)+' · '+p.title)+'">'+
    '<span class="cardPic">'+shot(p,'thumb')+
    (!p.picture?'<span class="cardNotice">'+(['m','r'].includes(p.origin)?'Описание':'У источника')+'</span>':'')+'</span>'+
    '<span class="cardBody"><span class="cardDate">'+date(p)+(detail?'<small>'+esc(detail)+'</small>':'')+'</span>'+
    '<span class="cardTitle">'+title+'</span>'+(mode==='galleryCard'?'<span class="cardSource">'+esc(prettySource(p))+'</span>':'')+'</span></button>'
}

function aerialLinks(p) {
  if(!p.area)return ''
  return '<nav class="frameChoices" aria-label="Участки аэрофотосъёмки"><b>Местность на снимке</b>'+
    p.frames.map(a=>'<a href="./?id='+a.id+'"'+(a===p.area?' aria-current="true"':'')+'>'+esc(a.label)+'</a>').join('')+'</nav>'
}

function facts(p) {
  const scene=p.grade==='C'
  const label=scene?'Место в кадре':p.kind==='air'?'Аэросъёмка':p.grade==='P'?'По данным PastVu':p.grade==='A'?'Точка съёмки':'Примерная точка'
  const az=p.deg!==null?'<span class="azimuth" title="По часовой стрелке от севера"><i style="transform:rotate('+p.deg+'deg)">'+icon('direction',18)+'</i>'+p.deg+'° · '+direction(p)+'</span>':''
  const detail=p.place?'<p class="place">'+icon('pin',17)+'<span>'+esc(p.place)+'</span></p>':''
  const flags=p.flags?'<span class="warning">В публикациях расходятся '+p.flags.split(' ').map(w=>({dates:'даты',pins:'координаты',bearings:'направления'})[w]).filter(Boolean).join(', ')+'.</span>':''
  const accuracy=p.radius?' · ≈ '+meters(p.radius):''
  return '<div class="facts">'+(az||'<span>'+icon('pin',16)+(p.kind==='inside'?'Интерьер':scene?'Объект в кадре':'Направление неизвестно')+'</span>')+
    (scene?'':'<span>'+label+accuracy+'</span>')+'</div>'+detail+flags
}

export function moreInfo(p,meta) {
  const [refs,ev,dt,checks=[]]=meta || [[],'','']
  const coordinates=p.lat.toFixed(6)+', '+p.lon.toFixed(6)
  const guide=p.grade==='C'?'Точка обозначает объект или участок, который виден на снимке. Место фотографа неизвестно.':
    p.grade==='P'?'Координаты перенесены из карточки PastVu. '+(p.deg!==null?'Азимут показывает середину сектора, указанного на PastVu.':''):
    (p.grade==='B'?'Положение фотографа оценено приблизительно.':'Ориентиры ограничивают возможную точку съёмки.')+(p.radius?' Оценка радиуса — '+meters(p.radius)+'.':'')
  return '<details class="evidence"><summary>О привязке'+(refs.length?' и публикациях':'')+icon('down',17)+'</summary>'+
    '<p>'+esc(guide)+'</p><button class="coords" data-coords="'+coordinates+'" title="Копировать координаты">'+coordinates+icon('link',14)+'</button>'+
    (dt?'<p>'+esc(dt)+'</p>':'')+(ev?'<p>'+esc(ev)+'</p>':'')+
    (refs.length?'<h4>Другие публикации</h4>'+refs.map(([s,u,name])=>external(u,esc(s)+(name?' · '+esc(name):'')+' '+icon('out',13))).join(''):'')+
    (checks.length?'<h4>Сверка места</h4><div class="sourcesChecked">'+checks.map(([name,url])=>external(url,esc(name)+' '+icon('out',12))).join('')+'</div>':'')+
    '<small>Код в базе · '+esc(p.id)+'</small></details>'
}

export function panel(p,rows,meta,stack) {
  const near=nearby(rows,p,12)
  const pics=near.filter(([r])=>r.picture)
  const neighbors=pics.length>=3 ? pics.slice(0,3) : near.slice(0,3)
  const name=esc(prettySource(p))
  const badge=p.origin==='r'?'По архивной подписи':p.origin==='m'?'По описанию музея':p.origin==='a'?'Сверх PastVu':'PastVu'
  const by=p.author?'<div class="author">'+esc(p.author)+'</div>':''
  const info=(p.locator&&!p.picture || p.origin==='p'||p.archiveIds?.length&&p.locator.startsWith('Собрание Smolensk · ')||p.wartime?.length&&p.locator.startsWith('Альбом Aml · №'))?'':'<p class="locator">'+esc(p.locator)+'</p>'
  const top='<div class="panelNav"><div class="shortSteps">'+
    button('Предыдущий кадр','left','data-step="-1"')+button('Следующий кадр','right','data-step="1"')+
    '</div><span class="stamp">'+(stack?count(stack.length)+' здесь':'Карточка снимка')+'</span>'+
    button('Поделиться ссылкой','share','data-share')+button('Убрать карточку','close','data-hide')+'</div>'
  const stub='<button class="mobileSummary" data-open-drawer>'+ '<span class="stubPic">'+shot(p,'thumb')+'</span>'+
    '<span><b>'+date(p)+'</b><strong>'+esc(p.title)+'</strong></span>'+icon('down',17)+'</button>'
  const source='<div class="sourceLine">'+external(p.url,name+icon('out',15),'sourceName')+ (p.origin==='p'?'':'<span>'+badge+'</span>')+'</div>'
  const berlinLine=p.berlin?'<p class="bookLine">'+external('https://berlin.museum-digital.de/object/'+p.berlin[0],
    'Музей Берлин-Карлсхорст · '+esc(p.berlin[1])+' '+icon('out',12))+'</p>'+
    (p.berlin[2]?'<p class="notice">'+esc(p.berlin[2])+'</p>':'')+
    '<p class="bookLine"><a href="?q='+encodeURIComponent('Берлин-Карлсхорст')+'&amp;view=gallery">Кадры из коллекции музея</a></p>':''
  const museumLine=p.credits.map(([code,reg,inventory,reason])=>'<p class="bookLine">'+esc(reason)+' · '+
    external('https://goskatalog.ru/portal/#/collections?id='+code,esc(inventory||'Госкаталог '+(reg||code))+' '+icon('out',12))+'</p>').join('')
  const series=new Set([...(p.inventory?[p.inventory[0]]:p.origin==='m'?[p.locator]:[]),...p.credits.map(c=>c[2])].map(v=>/^(СОМ \d+|СМЗ КП \d+|ГНИМА (?:НФ-)?ОФ-\d+|ММГ К-\d+)\//.exec(v)?.[1]).filter(Boolean))
  const fileLine=p.inventory?'<p class="bookLine"><a href="?q='+encodeURIComponent(p.inventory[0])+'&amp;view=gallery">Открыть дело · '+esc(p.inventory[0])+'</a></p>'+
    '<p class="bookLine">'+external('https://github.com/watchmesink/smolensk-photo-history/tree/main/base/methods/shchusev-5755','Указатель листов и сверка '+icon('out',12))+'</p>':''
  const xii=p.shelf.some(v=>v.includes('гми спб инв xii '))?
      '<p class="bookLine"><a href="?q=XII&amp;view=gallery">ГМИ Санкт-Петербурга · раздел XII</a></p>':''
  const seriesLine=xii+[...series].filter(v=>rows.some(r=>r.id!==p.id&&(r.locator.startsWith(v+'/')||r.credits.some(c=>c[2].startsWith(v+'/'))))).map(v=>'<p class="bookLine"><a href="?q='+encodeURIComponent(v)+'&amp;view=gallery">Открыть серию · '+esc(v)+'</a></p>').join('')
  const collectionLine=p.archiveIds?.length?'<p class="bookLine">Собрание Smolensk · '+p.archiveIds.map(id=>'<a href="'+archivePage(id)+'">'+id+'</a>').join(' · ')+'</p>':''
  const wartimeLine=p.wartime?.length?'<p class="bookLine">Альбом Aml · '+p.wartime.map(id=>'<a href="'+part(id)+'">'+label(id)+'</a>').join(' · ')+'</p>':''
  const albumLine=p.album?'<p class="bookLine">По описанию PastVu · <a href="?q='+encodeURIComponent('РНБ '+p.album)+'&amp;view=gallery">Подарочный альбом '+esc(p.album)+' года</a></p>':''
  const bookLine=p.editions.map(k=>'<p class="bookLine">В источниках PastVu · <a href="?book='+k+'&amp;view=gallery">«'+esc(books[k][0])+'», '+books[k][2]+'</a></p>').join('')
  const uncertain=p.inventory?'<p class="notice">Дата относится к делу. На листах могут быть более ранние снимки и повторные отпечатки. До сверки они не входят в число дополнительных фотографий.</p>':['r','m'].includes(p.origin)?'<p class="notice">'+(p.origin==='m'?'Место и дата по музейной описи. Дата может относиться к отпечатку.':'Место определено по архивной подписи.')+' Сверка на повторы ещё не завершена.</p>':''
  const more=neighbors.length?'<section class="near"><div class="nearTop"><h3>Снимки рядом</h3>'+
    (near.length>3?'<button class="subtle" data-near>Ещё '+icon('arrow',15)+'</button>':'')+'</div><div class="neighbors">'+
    neighbors.map(([r,d])=>smallCard(r,'nearCard',meters(d))).join('')+'</div></section>':''
  return stub+top+preview(p)+'<div class="description">'+
    '<div class="date">'+date(p)+'</div><h1>'+esc(p.title)+'</h1>'+by+
    aerialLinks(p)+facts(p)+source+wartimeLine+collectionLine+info+bookLine+albumLine+berlinLine+museumLine+fileLine+seriesLine+credit(p)+uncertain+
    '<div id="moreInfo">'+moreInfo(p,meta)+'</div>'+ more +
    '<div id="allNear" hidden></div></div>'
}

export function viewSource(p) {
  return external(p.url,esc(prettySource(p))+' '+icon('out',16))+
    (p.author?'<span>'+esc(p.author)+'</span>':'')+credit(p)
}
