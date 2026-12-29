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
 const alt=true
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
   if(v===127){
    mirror((l,p)=>{l(6,10,9,9);l(4,12,6,14);p(9,13);p(3,10)})
    line(0,12,0,15);dot(-7,16);dot(8,7)
    return [...dots].sort((a,b)=>a-b)
   }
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
  // Unrolled body shrinks as the left tip spirals over it.
  const head=10-Math.round(n/3)
  line(4,12,4,head+1,5,head,8,head,9,head+1,9,head+3,7,head+5,6,15)
  dot(7,head+2)
  if(n>=6){
   let h=head-(n-5)-1
   line(5,head,5,h);line(8,head,9,h)
   if(n>=7){dot(4,h);dot(10,h)}
  }
  const tails=[
   [-10,13,-8,12,-5,13,-2,12,1,13,4,12],
   [-10,13,-10,10,-9,9,-8,9,-8,12,-6,13,-2,12,1,13,4,12],
   [-10,13,-10,10,-8,8,-6,8,-5,9,-5,11,-7,11,-7,10],
   [-9,13,-9,9,-7,7,-4,7,-3,8,-3,11,-4,12,-6,12,-7,11,-7,10,-6,9,-5,9],
   [-8,13,-8,8,-6,6,-3,6,-1,8,-1,11,-3,13,-5,13,-6,12,-6,9,-5,8,-4,8,-3,9,-3,10],
   [-7,13,-7,7,-5,5,-2,5,0,7,0,11,-2,13,-4,13,-5,12,-5,8,-4,7,-3,7,-2,8,-2,10],
   [-7,13,-7,7,-4,4,-1,4,1,6,1,11,-1,13,-4,13,-5,12,-5,8,-3,6,-2,6,-1,7,-1,10,-2,11,-3,10],
   [-7,13,-7,6,-4,3,-1,3,2,6,2,11,0,13,-4,13,-5,12,-5,7,-3,5,-1,5,0,6,0,10,-1,11,-3,11,-3,8],
   [-7,13,-7,5,-4,2,-1,2,2,5,2,11,0,13,-4,13,-5,12,-5,6,-3,4,-1,4,0,5,0,10,-1,11,-3,11,-3,7,-2,6]
  ]
  const path=tails[n],x=path[0]
  line(6,15,x+(n>=4?3:1),15,x,13)
  line(...path)
  if(n>=2)line([-1,-1,-5,-3,-1,0,1,2,2][n],11,Math.min(3,n-3),13,4,12)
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
