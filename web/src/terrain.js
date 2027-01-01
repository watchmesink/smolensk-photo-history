// The only tile surfaces are blank canvases which we draw from local OpenStreetMap vectors.
import * as L from 'leaflet'

const OX=2**27+23900000, OY=2**27-49000000
const polygons=new Set(['zone','sand','forest','park','water','building','historic'])
const landmarks=[
  [54.788776,32.054337,'Успенский собор',14],
  [54.797931,32.034483,'Вокзал',13],
  [54.77774,32.05180,'пл. Победы',14],
  [54.79513,32.04796,'Колхозная пл.',14],
  [54.78247,32.03973,'Лопатинский сад',14,'park'],
  [54.78081,32.04601,'Блонье',15,'park'],
  [54.77999,32.04372,'Громовая башня',16],
  [54.78985,32.06508,'Башня Веселуха',15],
  [54.78646,32.06536,'Башня Орёл',16],
  [54.79048,32.04753,'Пятницкая башня',16],
  [54.79642,32.03768,'Петропавловская церковь',16],
  [54.78629,32.05417,'Троицкий собор',17],
  [54.78472,32.04946,'Вознесенский собор',16],
  [54.77960,32.04570,'Башня Донец',17],
  [54.78059,32.04187,'Башня Бублейка',17],
  [54.78125,32.04002,'Копытенская башня',17],
  [54.78033,32.05909,'Никольская башня',16],
  [54.78427,32.06363,'Спасо-Преображенский собор',17],
  [54.77770,32.05317,'Кинотеатр «Октябрь»',17],
]
function unpack(line,box) {
  const data = new Int32Array(line.length)
  let x=0,y=0
  for(let i=0;i<line.length;i+=2){
    x+=line[i];y+=line[i+1]
    data[i]=x;data[i+1]=y
    if(x<box.l)box.l=x
    if(x>box.r)box.r=x
    if(y<box.t)box.t=y
    if(y>box.b)box.b=y
  }
  return data
}
const intersects=(a,l,t,r,b)=>a.r>=l&&a.l<=r&&a.b>=t&&a.t<=b

function prepare(features,poly) {
  const bins=new Map(), large=[]
  const pieces=features.map(line=>{
    const f={l:Infinity,r:-Infinity,t:Infinity,b:-Infinity}
    f.rings=(poly?line:[line]).map(seq=>unpack(seq,f))
    const [l,t,r,b]=[f.l,f.t,f.r,f.b].map(n=>Math.floor(n/8192))
    if ((r-l+1)*(b-t+1)>64)large.push(f)
    else for(let j=t;j<=b;j++)for(let i=l;i<=r;i++){
      const key=j*2048+i
      if(!bins.has(key))bins.set(key,[])
      bins.get(key).push(f)
    }
    return f
  })
  return {pieces,find(l,t,r,b) {
    const seen=new Set(large)
    for(let j=Math.floor(t/8192);j<=Math.floor(b/8192);j++)for(let i=Math.floor(l/8192);i<=Math.floor(r/8192);i++){
      const group=bins.get(j*2048+i)
      if(group)for(const p of group)seen.add(p)
    }
    return [...seen].filter(f=>intersects(f,l,t,r,b))
  }}
}
function drawTile(ctx,groups,coords,size) {
  const z=coords.z,units=2**(20-z)
  const ox=coords.x*size*units-OX, oy=coords.y*size*units-OY
  const factor=2**(z-15)
  const w=(px,lowest=.6)=>Math.max(lowest,px*factor)
  const margin=units*(18+w(10))
  const bounds=[ox-margin,oy-margin,ox+size*units+margin,oy+size*units+margin]
  ctx.fillStyle='#efece3'
  ctx.fillRect(0,0,size,size)
  const found={}
  function add(shape) {
    for(const a of shape.rings){
      ctx.moveTo((a[0]-ox)/units,(a[1]-oy)/units)
      for(let i=2;i<a.length;i+=2)ctx.lineTo((a[i]-ox)/units,(a[i+1]-oy)/units)
    }
  }
  const get=key=>found[key]??(found[key]=groups[key]?.find(...bounds)||[])
  function fill(key,ink,outline=null,px=0.5) {
    ctx.fillStyle=ink
    if(outline){ctx.strokeStyle=outline;ctx.lineWidth=px}
    for(const shape of get(key)){
      if(shape.r-shape.l<units*.9 && shape.b-shape.t<units*.9)continue
      ctx.beginPath();add(shape);ctx.fill('evenodd')
      if(outline)ctx.stroke()
    }
  }
  function line(key,ink,px,dash=null) {
    const list=get(key)
    if(!list.length)return
    ctx.beginPath()
    ctx.lineJoin='round'
    ctx.lineCap=dash?'butt':'round'
    for(const shape of list)add(shape)
    ctx.lineWidth=px;ctx.strokeStyle=ink
    if(dash)ctx.setLineDash(dash)
    ctx.stroke()
    if(dash)ctx.setLineDash([])
  }
  fill('zone','#e8e5de')
  fill('forest','#cbdac1')
  fill('park','#d6e2cb')
  fill('sand','#f3e7c7')
  line('stream','#a6cbd6',w(.94,.65))
  fill('water','#a9cfdc','#97bfcd',.75)
  if(z>=14)fill('building',z<16?'#dfdbd1':'#ded8cc',z>=16?'#d2cbbe':null,Math.min(1.15,w(.24,.5)))
  fill('historic','#cdbfa9',z>=15?'#b4a389':null)
  if(z>=15)line('path','#fffdf7',w(1.3,1),[3,2])
  if(z>=14)line('yard','#fbfaf6',w(2.4,1))
  const roads=[['lane',w(3.8,1.1)],['street',w(5.5,1.7)],['main',w(7.5,2.1)]]
  if(z>=13)line('bridge','#bab6aa',w(8.7,3))
  for(const [k,l] of roads)if(z>=13||k!=='lane')line(k,'#d7d1c3',l+Math.min(2,.8+factor*.4))
  for(const [k,l] of roads)if(z>=13||k!=='lane')line(k,'#fffefa',l)
  if(z>=14)line('tram','#d6cbc1',w(.5,.4))
  line('rail','#b0ada7',w(1.5,.75))
  if(z>=14)line('rail','#fcfaf2',w(.75,.4),[5,4])
  line('wall','#ac826d',w(2.5,1.2))
  if(z>=16)line('wall','#ddaf96',w(1.5,1.1))
}

function along(data){
  let total=0
  for(let i=2;i<data.length;i+=2)total+=Math.hypot(data[i]-data[i-2],data[i+1]-data[i-1])
  let remaining=total/2
  for(let i=2;i<data.length;i+=2){
    const dx=data[i]-data[i-2],dy=data[i+1]-data[i-1],len=Math.hypot(dx,dy)
    if(remaining<=len&&len>0){
      const theta=Math.atan2(dy,dx)*180/Math.PI
      return [data[i-2]+dx*remaining/len,data[i-1]+dy*remaining/len,theta>90?theta-180:theta< -90?theta+180:theta,total]
    }
    remaining-=len
  }
}

export function localMap(map,doc) {
  const groups={}
  const add=paths=>{for(const [k,p] of Object.entries(paths))groups[k]=prepare(p,polygons.has(k))}
  add(doc.paths)
  const layer=new (L.GridLayer.extend({
    createTile(coords) {
      const canvas=document.createElement('canvas'),s=this.getTileSize().x
      const dpr=Math.min(2,window.devicePixelRatio || 1)
      canvas.width=canvas.height=Math.round(dpr*s)
      const ctx=canvas.getContext('2d',{alpha:false})
      ctx.scale(dpr,dpr)
      drawTile(ctx,groups,coords,s)
      return canvas
    }
  }))({tileSize:512,keepBuffer:1,noWrap:true,updateWhenZooming:false,updateWhenIdle:true})
  layer.addTo(map)
  const rank={main:3,street:2,lane:1}
  const streets=doc.streets.map(([n,k,i])=>{
    const geo=along(groups[k].pieces[i].rings[0])
    if(!geo)return null
    const name=n.replace(/^улица /,'ул. ').replace(/ улица$/,' ул.').replace(/^проспект /,'пр-т ').replace('переулок','пер.').replace(/^площадь /,'пл. ')
    return {name,k,geo}
  }).filter(Boolean).sort((a,b)=>rank[b.k]-rank[a.k]||b.geo[3]-a.geo[3])
  const riverLabels=[]
  const water=groups.water.pieces.find(p=>p.r-p.l>110000)
  if(water){
    const line=water.rings[0]
    for(let x=water.l+500;x<water.r;x+=800){
      const ys=[]
      for(let i=2;i<line.length;i+=2){
        const ax=line[i-2],bx=line[i]
        if((ax<=x&&x<bx)||(ax>x&&x>=bx))ys.push(line[i-1]+(x-ax)*(line[i+1]-line[i-1])/(bx-ax))
      }
      ys.sort((a,b)=>a-b)
      for(let j=1;j<ys.length;j+=2){
        const diff=ys[j]-ys[j-1]
        if(diff>390&&diff<2400)riverLabels.push([x,(ys[j]+ys[j-1])/2])
      }
    }
  }
  const host=map.createPane('map-labels')
  host.style.zIndex='370';host.style.pointerEvents='none'
  host.classList.add('leaflet-zoom-hide')
  function labels(taken=[]) {
    const z=map.getZoom(),units=2**(20-z),size=map.getSize(),corner=map.containerPointToLayerPoint([0,0])
    const offset=map.getPixelBounds().min
    const coords=(x,y)=>[(x+OX)/units-offset.x,(y+OY)/units-offset.y]
    const boxes=[...taken], used=new Set()
    const content=document.createDocumentFragment()
    function label(name,x,y,type,rotation=0){
      if(x<3||x>size.x-3||y<8||y>size.y-8||used.has(name)&&type!=='river')return false
      const l=name.length*(type==='district'?4.7:3.3)+4,t=rotation*Math.PI/180
      const w=Math.abs(Math.cos(t))*l+Math.abs(Math.sin(t))*7
      const h=Math.abs(Math.cos(t))*7+Math.abs(Math.sin(t))*l
      if(boxes.some(b=>Math.abs(x-b[0])<b[2]+w+4&&Math.abs(y-b[1])<b[3]+h+4))return false
      const span=document.createElement('span')
      span.className='ml '+type
      span.style.transform='translate3d('+Math.round(corner.x+x)+'px,'+Math.round(corner.y+y)+'px,0) translate(-50%,-50%) rotate('+rotation.toFixed(1)+'deg)'
      span.textContent=name;span.setAttribute('aria-hidden','true')
      content.append(span)
      boxes.push([x,y,w,h])
      used.add(name)
      return true
    }
    let lastRiver=null
    if(z>=12)for(const [x,y]of riverLabels){
      const [a,b]=coords(x,y)
      if(lastRiver!==null&&a-lastRiver<420)continue
      if(label('Днепр',a,b,'river'))lastRiver=a
    }
    for(const [lat,lon,name,min,style] of landmarks) {
      if(z<min)continue
      const {x,y}=map.latLngToContainerPoint([lat,lon])
      for(const dy of [0,25,-25,42,-42])if(label(name,x,y+dy,style||'sight'))break
    }
    if(z<=14)for(const [name,x,y]of doc.neighborhoods)label(name,...coords(x,y),'district')
    for(const {name,k,geo:[x,y,a,l]} of streets){
      if((z<14&&k!=='main')||(z<15&&k==='lane')||l/units<name.length*4.8)continue
      label(name,...coords(x,y),k==='lane'?'minor':'road',a)
    }
    host.replaceChildren(content)
  }
  return {labels,installHouses(doc){add(doc.paths);if(map.getZoom()>=14)layer.redraw()}}
}
