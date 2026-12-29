function sprite(kind,v){
 const dots=new Set(), n=Math.round(v*8/127);
 function dot(x,y){x+=10;if(x<0||x>20||y<0||y>16)throw Error([kind,n,x,y]);dots.add(y*21+x)}
 function line(...arr){for(let j=2;j<arr.length;j+=2){
  let [x,y,a,b]=arr.slice(j-2,j+2),d=Math.max(Math.abs(x-a),Math.abs(y-b),1)
  for(let k=0;k<=d;k++)dot(Math.round(x+(a-x)*k/d),Math.round(y+(b-y)*k/d))
 }}
 function mirror(fn){for(let s of [-1,1])fn((...p)=>line(...p.map((a,i)=>i%2?a:s*a)),(x,y)=>dot(s*x,y))}
 if(kind===0){
  const y=4-Math.round(n*.5), w=8
  mirror((l,p)=>{
   l(0,y+3,2,y+3,2,y+1,3,y,5,y,6,y+1,6,y+4,5,y+5,3,y+5,2,y+4)
   l(4,y+2,4,y+3)
   l(6,y+4,w,y+5,w,y+8,w-2,y+10,0,y+10)
   p(1,y+6)
   l(0,y+8,n>=4?3:2,y+8,n>=4?4:3,y+7,4,y+7)
   if(n>=2)l(5,y+10,5,14,7,15,7,16,3,16,3,y+10)
   if(n>=5)l(0,15,3,15)
   if(n>=6)l(5,12,7,11,9,13,9,15,7,15)
   if(n===7||n===8)p(6,y+7)
  })
 }else if(kind===1){
  const y=8-Math.floor(n/3),r=6+Math.floor(n/6),e=9-n;
  mirror((l,p)=>{
   l(0,y,2,y)
   if(n<4){
    const t=8+Math.min(n,2)
    l(2,y,4,y-2,t-2,y-2,t,y,t,y+2,t-1,y+3,r,y+2)
   }else{
    let t=7-Math.floor((n-3)*.6)
    l(2,y,2,y-2,t-2,e-1,t,e-1,t+1,e,t+1,e+2,5,y+1)
    if(n>=5)l(t-1,e+1,4,y-1)
   }
   l(r-2,y+1,r,y+3,r,13,r-2,15,0,15)
   if(n<2)l(2,11,2,12)
   else if(n<7)l(3,10,3,11)
   else l(2,10,3,9,4,10)
   if(n>=4)l(4,12,r-2,12)
   if(n>=2)l(2,16,4,16)
  })
  if(n<4)dot(0,13)
  else line(-1,12,0,13,1,12)
 }else if(kind===2){
  let w=6+Math.floor(n/4),y=4-Math.floor(n/2),b=14+Math.floor(n/3)
  mirror((l,p)=>{
   l(0,y+3,w-4,y+3,w-1,y,w,y,w,11,w-1,b-2,w-3,b,0,b)
   l(6,10,10,9);l(6,12,10,13)
   if(n<2)l(2,10,3,10)
   else if(n<6)l(3,8,3,9)
   else l(2,9,3,8,4,9)
   if(n>=4)p(w-2,y+3)
   l(0,11,1,12,2,12,3,12)
  })
  dot(0,10)
  if(n>=5)line(-1,12,-1,13,0,14,1,13,1,12)
 }else if(kind===3){
  let t=8+Math.floor(n/4),y=8-n
  mirror((l,p)=>{
   l(0,7,1,7,3,4,3,12,1,15,0,15)
   l(3,9,5,y+2,t,y,t-1,y+3,t,y+7)
   l(t,y+7,t-2,y+6,5,y+8,4,11,3,12)
   p(1,9)
   if(n>3)p(1,12)
  })
  line(-1,11,1,11)
 }else if(kind===4){
  // A tiny rabbit in profile with the knot at the end of its nose.
  line(-10,14,-10,8,-9,6,-9,2,-8,1,-7,2,-7,5,-5,2,-4,2,-4,4,-5,6,-3,8,-3,11,-4,12,-4,15,-9,15,-10,14)
  if(n<6)line(-6,8,-6,9)
  else line(-7,9,-6,8,-5,9)
  line(-3,10,-1,10)
  line(-7,12,-6,11,-5,12)
  const w=2+n,h=2+Math.round(n*1.25),top=10-Math.round(h*.7),bot=top+h,m=Math.round(w/2),r=Math.max(1,Math.round(w*.32))
  line(0,10,0,top+r,r,top,w-r,top,w,top+r,w,bot-r,w-r,bot,r,bot,0,bot-r,0,10)
  if(n>=4)line(2,top+3,3,top+2)
  if(n===8)line(4,top+2,5,top+2)
 }else if(kind===5){
  const y=15-Math.ceil(n*1.4),w=6+Math.floor(n/3)
  mirror((l,p)=>{
   l(0,0,3,0,2,2,1,3,w,7,w,13,w-2,15,0,15)
   l(0,3,2,3)
  })
  function edge(h){return h>=7?w-1:Math.max(1,Math.floor((h-3)*(w-1)/4))}
  if(n){
   for(let x=-edge(y);x<=edge(y);x++){
    const z=y+Number(((x+n+16)%6)<3)
    if(z<15)dot(x,z)
   }
   for(let j=y+2;j<=14;j++)for(let i=-edge(j);i<=edge(j);i++){
    if((i+12)%4===2*(j%2) && (n<6||Math.abs(i)>4||j<9||j>13) && (j<14||Math.abs(i)<w-1))dot(i,j)
   }
  }
  if(n>=6){
   line(-3,10,-1,11,1,10,2,10,3,11,2,12,1,12,-1,11,-3,12,-3,10)
   if(n>=7)dot(4,9)
   if(n>=8)dot(3,7)
  }else if(n>=2)dot(2,y-2)
 }
 return [...dots].sort((a,b)=>a-b)
}
