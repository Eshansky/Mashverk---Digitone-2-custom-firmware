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
  // Pillow
  let h=n+3,t=14-h
  mirror((l,p)=>{
   l(0,t,4,t,7,t+1,9,t-1,8,t+2,9,Math.round((t+14)/2),8,12,9,15,7,13,4,14,0,14)
   if(n>=4)l(2,t+3,3,t+4,4,t+3)
  })
  if(n>=6)line(-1,10,1,10)
 }else if(kind===3){
  // Parachute
  let w=4+Math.round(n*.75),t=6-Math.round(n*.75),y=10-Math.round(n/4)
  mirror((l,p)=>{
   l(0,t,Math.floor(w*.5),t+1,w,Math.min(y,t+4),w,y,Math.round(w*.65),y-1,Math.floor(w*.4),y,0,y-1)
   l(w,y,1,14,0,14);l(0,16,1,16,1,14)
   if(n>=5)l(0,t,2,t+2,Math.floor(w*.4),y)
  })
 }else if(kind===4){
  // Tyre
  let h=n+7,y=15-h/2
  oval(0,y,8,h/2)
  oval(0,y,4,Math.max(1,Math.floor(h/2)-3+(h%2)*.5))
  if(n>=4)mirror((l,p)=>{l(6,Math.floor(y)-1,7,Math.floor(y))})
 }else{
  // Bell
  let w=3+Math.round(n*.7),t=10-n
  mirror((l,p)=>{
   l(0,t-2,1,t-2,1,t,0,t)
   l(0,t,Math.round(w/3),t,w-2,t+2,w-1,11,w,12,w,13,0,13)
   l(0,15,1,15,2,14)
   if(n>=6)l(9,7,10,6)
  })
  if(n>=4)line(-2,t+2,-3,t+3,-3,t+4)
 }
 return [...dots].sort((a,b)=>a-b)
}
