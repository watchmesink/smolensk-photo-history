import * as L from 'leaflet'
import {localMap} from './terrain.js'
import {groupPoints} from './group.js'
import {icon} from './icons.js'
import {count,date,linkTo} from './model.js'

const point=p=>[p.lat,p.lon]
const el=id=>document.getElementById(id)
const small=()=>matchMedia('(max-width: 760px)').matches
const animate=()=>!matchMedia('(prefers-reduced-motion: reduce)').matches
const offsetTop=()=>small()?60:54
const offsetBottom=()=>small()?80:155
function sector(p) {
  if(p.deg===null)return ''
  return '<span class="beam" style="transform:rotate('+p.deg+'deg)"><svg width="142" height="132" viewBox="0 0 142 132"><defs><linearGradient id="angle" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#e85a29" stop-opacity=".12"/><stop offset="1" stop-color="#e85a29" stop-opacity=".6"/></linearGradient></defs><path d="M71 132 10 24A124 124 0 0 1 132 24z" fill="url(#angle)" stroke="#d6502a" stroke-width="1.1" stroke-opacity=".85" stroke-linejoin="round"/><path d="M71 124V8" fill="none" stroke="#c34a21" stroke-dasharray="4 4" stroke-width="1.5"/></svg></span>'
}
function symbol(p,active){
  const arrow=p.deg!==null?'<span class="heading" style="transform:rotate('+p.deg+'deg)"></span>':''
  const center=active?icon(p.grade==='C'?'pin':'camera',20):''
  return (active?sector(p):'')+'<span class="pin '+(p.grade==='C'?'scene':'')+'">'+arrow+center+'</span>'
}

export function startMap(terrain, actions, start) {
  const map=L.map('map',{center:start?start.slice(0,2):[54.7861,32.0491],zoom:start?.[2]||15,zoomControl:false,attributionControl:false,
     minZoom:11,maxZoom:20,maxBounds:[[54.706,31.783],[54.855,32.18]],maxBoundsViscosity:.95,keyboard:true,
     preferCanvas:true,zoomSnap:1,zoomDelta:1,wheelPxPerZoomLevel:90,scrollWheelZoom:true})
  const surface=localMap(map,terrain), layer=L.layerGroup().addTo(map),peek=el('peek')
  const outlines=L.svg({padding:.45})
  let footprint
  let rows=[],focus=null,frame=0,last=null,groups=[],zoom=0,changing=false
  const getView=()=>[map.getCenter().lat,map.getCenter().lng,map.getZoom()]
  function hidePeek(){peek.hidden=true;peek.replaceChildren()}
  function showPeek(p,xy) {
    if(!matchMedia('(hover: hover)').matches || changing||p.id===focus?.id)return
    hidePeek()
    const img=linkTo(p,'thumb')
    if(img){
      const im=new Image()
      im.alt='';im.referrerPolicy='no-referrer';im.onerror=()=>im.remove()
      im.src=img;peek.append(im)
    }
    const text=document.createElement('span')
    const year=document.createElement('b')
    year.textContent=date(p)
    text.append(year,document.createTextNode(p.title));peek.append(text)
    const x=Math.min(map.getSize().x-137,Math.max(137,xy.x))
    peek.style.left=x+'px'
    peek.style.top=(xy.y<140?xy.y+24:xy.y-24)+'px'
    peek.style.transform='translate(-50%,'+(xy.y<140?'0':'-100%')+')'
    peek.hidden=false
  }
  function mark(xy,items,active=false){
    const n=items.length,p=items[0],cluster=n>1
    const size=active?38:cluster?Math.min(49,Math.round(24+Math.log2(n)*2.9)):20
    const value=cluster?count(n):p.title+' · '+date(p)
    const css=active?'chosen':cluster?'stack '+(n>60?'dense':n>12?'regular':'few'):'single'
    const html=cluster?'<span>'+n+'</span>':symbol(p,active)
    const marker=L.marker(map.containerPointToLatLng(xy),{
      icon:L.divIcon({className:'siteMark '+css,html,iconSize:[size,size],iconAnchor:[size/2,size/2]}),
      riseOnHover:!active,riseOffset:800,zIndexOffset:active?5000:cluster?20:0,keyboard:true,
      alt:value,autoPanOnFocus:false
    }).addTo(layer)
    const tag=marker.getElement()
    tag.setAttribute('aria-label',value)
    tag.dataset.pick=cluster?'group':p.id
    if(active)tag.setAttribute('aria-current','true')
    marker.on('click',()=>{
      hidePeek()
      if(cluster){
        const bounds=L.latLngBounds(items.map(point))
        if(map.getZoom()>=19||map.distance(bounds.getSouthWest(),bounds.getNorthEast())<12)actions.stack(items)
        else {
          const fit=map.getBoundsZoom(bounds,false,[90,170])
          const center=bounds.getCenter()
          const target=Math.min(Math.max(map.getZoom()+1,Math.min(map.getZoom()+3,fit)),20)
          fitted(center,target)
        }
      } else actions.select(p)
    })
    if(!cluster&&!active){
      let hover
      marker.on('mouseover',()=>{clearTimeout(hover);hover=setTimeout(()=>{if(tag.isConnected)showPeek(p,xy)},145)})
      marker.on('mouseout remove',()=>{clearTimeout(hover);hidePeek()})
    }
    return size
  }
  function fitScale(){
    const a=map.containerPointToLatLng([0,0]), b=map.containerPointToLatLng([100,0])
    const meters=map.distance(a,b)
    const step=[5000,2000,1000,500,200,100,50,20,10,5,2,1].find(v=>v<=meters)||1
    el('scale').style.width=Math.round(step/meters*100)+'px'
    el('scale').textContent=step>=1000?step/1000+' км':step+' м'
    el('plus').disabled=map.getZoom()>=20
    el('minus').disabled=map.getZoom()<=11
  }
  function paint() {
    frame=0
    if(!el('map').offsetWidth)return
    hidePeek()
    const z=map.getZoom(),size=map.getSize(),pad=45
    if(last!==rows||zoom!==z){
      const radius=z<=14?67:z===15?60:z<=17?50:z<=19?40:32
      groups=groupPoints(rows,p=>map.project(point(p),z),radius)
      last=rows;zoom=z
    }
    const current=focus&&map.latLngToContainerPoint(point(focus))
    const corner=map.getPixelBounds().min
    const taken=[]
    layer.clearLayers()
    for(const g of groups){
      const xy=L.point(g.x-corner.x,g.y-corner.y)
      if(xy.x< -pad||xy.y< -pad||xy.x>size.x+pad||xy.y>size.y+pad)continue
      const members=g.items.filter(r=>r!==focus)
      if(!members.length)continue
      if(current && current.distanceTo(xy)<42) {
        const d=xy.subtract(current),ang=d.x||d.y?Math.atan2(d.y,d.x):Math.PI
        xy.x=current.x+Math.cos(ang)*47;xy.y=current.y+Math.sin(ang)*47
        if(members.length===1) {
          // A separate stack selector is displaced to leave the actual camera pin at its coordinate.
          const truth=map.latLngToContainerPoint(point(members[0]))
          if(truth.distanceTo(current)>29){xy.x=truth.x;xy.y=truth.y}
          else {
            const end=map.containerPointToLatLng(xy)
            L.polyline([point(members[0]),end],{interactive:false,color:'#375960',opacity:.8,weight:1,dashArray:'2 2'}).addTo(layer)
          }
        }
      }
      const radius=mark(xy,members)/2
      taken.push([xy.x,xy.y,radius,radius])
    }
    if(current) {
      mark(current,[focus],true)
      taken.push([current.x,current.y,23,23])
    }
    surface.labels(taken)
    fitScale()
    actions.moved()
  }
  function repaint(){if(!frame)frame=requestAnimationFrame(paint)}
  function fitted(where,z){
    const projected=map.project(where,z).add([0,(offsetBottom()-offsetTop())/2])
    map.setView(map.unproject(projected,z),z,{animate:animate()&&Math.abs(z-map.getZoom())<=2})
  }
  function locate(p,zoomIn=false){
    if(!p)return
    if(p.area){
      // The card can change the map width before the first ResizeObserver pass.
      map.invalidateSize({animate:false,pan:true})
      map.fitBounds(p.area.corners,{animate:false,paddingTopLeft:[32,offsetTop()],paddingBottomRight:[50,offsetBottom()],maxZoom:17})
      return
    }
    const z=zoomIn?Math.max(16,map.getZoom()):map.getZoom()
    fitted(point(p),z)
  }
  function ensure(p){
    if(!p)return
    const xy=map.latLngToContainerPoint(point(p)),box=map.getSize()
    if(xy.x<38||xy.y<offsetTop()||xy.x>box.x-50||xy.y>box.y-offsetBottom())locate(p)
  }
  function fit(list=rows){
    if(!list.length)return
    const bounds=L.latLngBounds(list.map(point))
    map.fitBounds(bounds,{animate:false,paddingTopLeft:[32,offsetTop()],paddingBottomRight:[50,offsetBottom()],maxZoom:17})
    repaint()
  }
  function resize(){
    if(!el('map').offsetWidth)return
    map.invalidateSize({animate:false,pan:true})
    repaint()
  }
  new ResizeObserver(resize).observe(el('map'))
  map.on('movestart zoomstart',()=>{changing=true;hidePeek()})
  map.on('moveend zoomend',()=>{changing=false;repaint()})
  map.on('click',()=>actions.empty())
  el('plus').onclick=()=>map.zoomIn()
  el('minus').onclick=()=>map.zoomOut()
  el('mapCount').onclick=()=>fit()
  el('target').onclick=()=>{if(focus)locate(focus,true);else fit()}
  return {
    set(next,p){
      rows=next;focus=p
      footprint?.remove()
      footprint=p?.area?L.polygon(p.area.corners,{renderer:outlines,className:'photoExtent',
        color:'#b4451e',weight:3,fillOpacity:.13,interactive:false,dashArray:'8 4'}).addTo(map):null
      repaint()
    },
    installHouses(doc){surface.installHouses(doc);repaint()},
    center(v){if(v)map.setView(v.slice(0,2),v[2],{animate:false})},
    locate, ensure, fit, resize, getView, hidePeek
  }
}
