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
 if(kind===0){
  // Profile blowing gum
  line(-4,10,-4,12,-6,13,-8,12,-10,10,-10,5,-9,3,-7,1,-4,1,-2,3,-2,7,-4,8)
  line(-6,4,-6,5)
  dot(-8,8)
  let r=[1,2,2,3,4,4,5,6,7][n],x=r-4,y=9
  oval(x,y,r,n===2||n===5?r+1:r)
  if(n>=5)line(Math.round(x)-1,9-Math.round(r)+2,Math.round(x),9-Math.round(r)+2)
 }else if(kind===1){
  const r=2+n*.5,w=Math.round(r*.92),c=12-r
  oval(0,c,w,r)
  if(n>4)line(-w+2,Math.round(c)-1,-w+3,Math.round(c)-2)
  line(-1,13,1,13);line(0,14,1,15,0,16)
 }else if(kind===2){
  // Ghost
  let t=8-n,w=5+Math.floor(n/2)
  mirror((l,p)=>{
   l(0,t,w-3,t,w-1,t+1,w,t+3,w,13,w-2,15,w-4,13,0,15)
   l(2,t+3,2,t+4);if(n>=3)l(0,t+6,0,t+7)
   if(n>=3)l(w,t+6,Math.min(10,w+2),t+5,Math.min(10,w+2),t+3)
  })
 }else if(kind===3){
  // Dough rising in a tin
  let t=9-n,w=7+Math.floor(n/3)
  mirror((l,p)=>{
   l(0,10,8,10,6,16,0,16)
   l(0,t,w-4,t,w-2,t+1,w,Math.min(t+3,9),w,9,7,10)
   if(n>3)l(3,t+2,3,t+3)
  })
  if(n>4)line(-1,t+4,0,t+5,1,t+4)
 }else if(kind===4){
  // Jellyfish
  let w=5+Math.ceil(n/2),y=6-Math.round(n*.75)
  mirror((l,p)=>{
   l(0,y,w-3,y,w-1,y+2,w,y+4,w,12,w-2,11,w-3,12,0,11)
   l(2,Math.min(9,y+3),2,Math.min(9,y+4))
   let x=w-2
   l(x,12,x,13,x-1,14,x,15)
  })
  line(0,12,0,13,1,14,0,16)
 }else if(kind===5){
  // Bomb
  let r=2+Math.floor(n/2),h=2+Math.ceil(n/2),t=16-2*h
  oval(-1,16-h,r,h)
  line(0,t,1,t-2,3,t-2,5,t-3)
  if(n>3)line(-r+1,16-h,-r+2,15-h)
  if(n>1){dot(7,t-3);dot(6,t-1);dot(4,t-4)}
  if(n>5)line(7,t-4,9,t-4)
 }else if(kind===6){
  // Spinning sparkle
  let w=2+n,h=Math.min(8,2+n),a=Math.round(w*.4),b=Math.round(h*.4)
  mirror(l=>{for(let s of [-1,1])l(0,8+s*h,a,8+s*b,w,8)})
  if(n>=4)mirror(l=>{for(let s of [-1,1])l(a+1,8+s*(b+1),w-1,8+s*(h-1))})
 }else{
  // Bellows
  let w=2+n,h=5+Math.floor(n/4)
  mirror((l,punch)=>{
   if(w>=4)l(w-2,8-h,w,8-h,w,8+h,w-2,8+h,w-2,8-h)
   if(w<4)l(0,8-h,w,8-h,w,8+h,0,8+h);else if(w>=6){punch(w-1,8)}
   for(let x=0;x<w-2;x++)for(let s of [-1,1])l(x,8+s*(h-x%2),x+1,8+s*(h-(x+1)%2))
   for(let x=1;x<w-2;x+=2)l(x,9-h,x,7+h)
  })
 }
 return [...dots].sort((a,b)=>a-b)
}
