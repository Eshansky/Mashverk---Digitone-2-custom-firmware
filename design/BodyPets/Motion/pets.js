function sprite(kind,v){
 const dots=new Set(), n=Math.round(v*8/127);
 function dot(x,y){x+=10;if(x<0||x>20||y<0||y>16)throw Error([kind,n,x,y]);dots.add(y*21+x)}
 function line(...arr){for(let j=2;j<arr.length;j+=2){
  let [x,y,a,b]=arr.slice(j-2,j+2),d=Math.max(Math.abs(x-a),Math.abs(y-b),1)
  for(let k=0;k<=d;k++)dot(Math.round(x+(a-x)*k/d),Math.round(y+(b-y)*k/d))
 }}
 function mirror(fn){for(let s of [-1,1])fn((...p)=>line(...p.map((a,i)=>i%2?a:s*a)),(x,y)=>dot(s*x,y))}
 function oval(x,y,w,h){
  for(let i=0;i<96;i++){
   let a=i*Math.PI/48
   dot(Math.round(x+w*Math.cos(a)),Math.round(y+h*Math.sin(a)))
  }
 }
 const alt=kind>=4
 function shine(x,y,r){
  if(r>=4)line(x-1,y-r+2,x-2,y-r+3)
 }
 if(kind%4===0){
  if(!alt){
   line(-5,7,-5,4,-7,2,-9,2,-10,3)
   line(-9,6,-8,5,-7,6)
   line(-5,7,-4,8,-2,8,-3,9,-2,10,-4,10,-5,11,-6,13,-8,14,-10,13)
   line(-8,9,-5,9)
   let r=[1,2,2,3,4,4,5,5,6][n]
   oval(r-2,9,r,r+([2,5,7,8].includes(n)?1:0))
   shine(r-2,9,r)
  }else{
   mirror(l=>{l(0,3,2,2,4,2,7,4,9,4,6,7,3,8,0,8);l(0,5,3,4,6,5,9,4)})
   let r=1+Math.ceil(n*.75),h=1+Math.round(n*.5)
   for(let i of dots)if(Math.abs(i%21-10)<r&&Math.floor(i/21)>4)dots.delete(i)
   oval(0,5+h,r,h)
   if(n>=4)line(-2,8,-3,9)
  }
 }else if(kind%4===1){
  const y=alt?[0,4,8,4,0,4,8,4,8][n]:n
  line(-10,y,-6,y);line(-8,y,-8,10)
  line(-10,16,-6,16);line(-10,15,-10,10,-6,10,-6,15)
  line(-6,14,-4,14,-3,16,2,16,4,14,4,12)
  const r=2+n*.5
  oval(4,12-r,Math.round(r*.9),r)
  line(3,13,5,13);shine(4,Math.round(12-r),Math.round(r))
 }else if(kind%4===2){
  if(n<6){
   function roll(x,s){
    let r=5-Math.floor((n+(alt?1:0))/2),y=14-r
    const l=(...a)=>line(...a.map((v,i)=>i%2?y+v:x+s*v))
    l(0,r,r-2,r,r,r-2,r,2-r,r-2,-r,2-r,-r,-r,2-r,-r,r-2,2-r,r,0,r)
    if(r>3)l(1-r,r-1,2-r,r-3,2-r,3-r,3-r,2-r,r-3,2-r,r-2,3-r,r-2,r-3,r-3,r-2,0,r-2,0,0)
    else if(r===3)l(0,0,1,0,1,1)
   }
   if(!alt){
    let x=-4+2*n
    roll(x,1)
    if(n){line(-9,14,x,14);line(-9,14,-9,11,x-5+Math.floor(n/2),11)}
   }else{
    let x=5+Math.floor(n/2)
    roll(x,1);roll(-x,-1)
    line(-x,14,x,14);line(-x+5-Math.floor((n+1)/2),11,x-5+Math.floor((n+1)/2),11)
   }
  }else{
   let t=27-3*n
   mirror(l=>{l(0,t,4,t,7,t+1,9,t-1,8,t+2,9,Math.round((t+14)/2),8,12,9,15,7,13,4,14,0,14)
    if(n>=7)l(2,t+3,3,t+4,4,t+3)})
   if(n===8)line(-1,10,1,10)
  }
 }else{
  const a=[0,1,0,-2,0,3,0,-4,4][n]
  function bell(...pts){
   const angle=alt?0:a*.11, c=Math.cos(angle),s=Math.sin(angle)
   line(...pts.map((v,i)=>Math.round(i%2?3+(v-3)*c-pts[i-1]*s:v*c+(pts[i+1]-3)*s)))
  }
  bell(-1,3,-1,1,1,1,1,3)
  for(let s of [-1,1])bell(0,3,s*2,3,s*4,5,s*4,9,s*6,12,0,12)
  let c=alt?a:Math.round(a*.55)
  if(alt)line(c-1,13,c,14,c+1,13);else bell(-1,13,0,14,1,13)
  if(alt)line(0,7,c,11)
  if(n>=2)mirror(l=>{
   if(alt||a===0)l(6,5,7,6,7,8,6,9)
   if(n>=5)l(8,2,10,4,10,7,9,8)
  })
 }
 return [...dots].sort((a,b)=>a-b)
}
