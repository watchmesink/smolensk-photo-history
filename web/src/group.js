// A stable grid in projected pixels keeps neighboring pins together when panning.
// Group on the full result set so panning across an edge doesn't change the count.
export function groupPoints(rows, project, radius) {
  const cells=new Map(), buckets=[]
  for(const p of rows){
    const {x,y}=project(p)
    const ix=Math.floor(x/radius),iy=Math.floor(y/radius)
    let group, best=radius*radius
    for(let i=ix-1;i<=ix+1;i++)for(let j=iy-1;j<=iy+1;j++){
      const candidates=cells.get(i+'_'+j)
      if(!candidates)continue
      for(const b of candidates){
        const dist=(b.cx-x)**2+(b.cy-y)**2
        if(dist<best){best=dist;group=b}
      }
    }
    if(!group){
      group={cx:x,cy:y,x,y,items:[]}
      const key=ix+'_'+iy
      if(!cells.has(key))cells.set(key,[])
      cells.get(key).push(group)
      buckets.push(group)
    }
    group.items.push(p)
    group.x+=(x-group.x)/group.items.length
    group.y+=(y-group.y)/group.items.length
  }
  return buckets
}
