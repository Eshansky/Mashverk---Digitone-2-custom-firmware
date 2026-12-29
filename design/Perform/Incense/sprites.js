// Relative tail, not a time in ms.
 if(k===1 && variant>=2){
  // Follow the plume. The tip dissolves into a single detached dot.
  function wisp(points){
   const last=round(a*(points.length-3))+2
   for(let j=0;j<=last;j++)dot(...points[j])
   if(last+2<points.length)dot(...points[last+2])
  }
  if(variant===2){
   // The tray stays in place. The lit tip follows the same diagonal as the stick.
   line(0,13,2,15,17,15,19,13,0,13)
   const tip=2+round(10*a), height=x=>5+(x>>1)
   if(v===-63){
    for(let x=2;x<=15;x++)dot(x,height(x))
    return px
   }
   for(let x=tip+2;x<=15;x++)dot(x,height(x))
   const y=height(tip)
   block(tip,y-1,2,2)
   // Smoke rises from the ember before bending back across the display.
   const stems=[
    [[2,3],[2,2],[3,1],[4,1]],
    [[3,3],[2,2],[3,1],[4,1]],
    [[4,4],[3,3],[3,2],[4,1]],
    [[5,4],[4,4],[3,3],[3,2],[4,1]],
    [[6,5],[5,4],[4,4],[3,3],[3,2],[4,1]],
    [[7,5],[6,5],[5,4],[4,4],[3,3],[3,2],[4,1]],
    [[8,6],[7,5],[6,5],[5,5],[4,4],[3,3],[3,2],[4,1]],
    [[9,6],[8,6],[7,5],[6,5],[5,5],[4,4],[3,3],[3,2],[4,1]],
    [[10,7],[9,6],[8,6],[7,6],[6,6],[5,5],[4,4],[3,3],[3,2],[4,1]],
    [[11,7],[10,7],[9,6],[8,6],[7,6],[6,6],[5,5],[4,4],[3,3],[3,2],[4,1]],
    [[12,8],[11,7],[10,7],[9,7],[8,7],[7,7],[6,6],[5,5],[4,4],[3,3],[3,2],[4,1]]
   ]
   const path=stems[tip-2].concat([[5,1],[6,1],[7,1],[8,2],[9,3],[10,4],[11,4],[12,4],[13,3],[14,2],[15,1],[16,1],[17,1],[18,2],[19,3],[20,3]])
   const count=1+round(a*27)
   for(let j=0;j<count;j++)dot(...path[j])
   if(a>.8){
    const eddy=[[14,5],[15,4],[16,3],[17,3]]
    for(let i=0;i<round((a-.8)*20);i++)dot(...eddy[i])
   }
  }
  if(variant===3){
   line(5,12,17,12,15,14,7,14,5,12)
   line(8,16,14,16)
   line(11,11,7,9);block(4,6,2,2)
   wisp([[4,4],[4,3],[5,2],[6,1],[7,1],[8,1],[9,2],[10,3],[11,4],[12,5],[13,6],[14,7],[15,7],[16,7],[17,6],[18,5],[18,4],[18,3],[17,2],[16,1],[15,1],[14,1],[13,2],[13,3],[14,4],[15,4]])
  }
  if(variant===4){
   let x=9+round(11*a)
   line(0,14,5,2,7,6,8+round((x-9)*.35),10,x,14,0,14)
   block(4,4,3,3);dot(4,7);dot(7,7)
   ring(15,3,2)
  }
  if(variant===5){
   // Each new peak rises smoothly as the foothill moves.
   const last=9+round(11*a)
   line(0,14,5,2)
   block(4,4,3,3);dot(3,7);dot(6,7)
   let x=5,y=2
   for(let i=6;i<=last;i++){
    const p=Math.min(14,2+12*(i-5)/Math.min(5,last-5))
    const r=round(14-Math.max(0,14-p,Math.min(8,(last-10)*1.8)-1.6*Math.abs(i-11),Math.min(4,last-15)-1.4*Math.abs(i-17)))
    const y2=(i===last)?14:r
    line(x,y,i,y2)
    x=i;y=y2
   }
   line(0,14,last,14)
  }
  return px
 }
