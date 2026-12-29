function sprite(kind,v){
 const dots=new Set(), n=Math.round(v*8/127);
 function dot(x,y){x+=10;if(x<0||x>20||y<0||y>16)throw Error([x,y]);dots.add(y*21+x)}
 function line(...arr){for(let j=2;j<arr.length;j+=2){
  let [x,y,a,b]=arr.slice(j-2,j+2),d=Math.max(Math.abs(x-a),Math.abs(y-b),1)
  for(let k=0;k<=d;k++)dot(Math.round(x+(a-x)*k/d),Math.round(y+(b-y)*k/d))
 }}
 function mirror(fn){for(let s of [-1,1])fn((...p)=>line(...p.map((a,i)=>i%2?a:s*a)),(x,y)=>dot(s*x,y))}
 if(kind===0){
  const y=8-Math.floor(n/3),r=6+Math.floor(n/6),e=9-n;
  mirror((l,p)=>{
   l(0,y,2,y)
   if(n<4){
    l(2,y,4,y-2,6+Math.min(n,2),y-2,8+Math.min(n,2),y,8+Math.min(n,2),y+2,7+Math.min(n,2),y+3,r,y+2)
   }else{
    let t=7-Math.floor((n-3)*.6);if(n==3)t=8
    l(2,y,2,y-2,t-2,e-1,t,e-1,t+1,e,t+1,e+2,5,y+1)
    if(n>=5)l(t-1,e+1,4,y-1)
   }
   l(r-2,y+1,r,y+3,r,13,r-2,15,0,15)
   if(n<2)l(2,11,2,12)
   else if(n<4)l(3,10,3,11)
   else if(n<7)l(3,10,3,11)
   else l(2,10,3,9,4,10)
   if(n>=4)l(4,12,r-2,12)
   if(n>=2)l(2,16,4,16)
  })
  if(n<4)dot(0,13)
  else line(-1,12,0,13,1,12)
 }else{
  const w=5+Math.round(n/2),y=6-Math.round(n*.6),b=14+Number(n>3)
  mirror((l,p)=>{
   l(0,y+2,1,y+2,3,y,5,y,6,y+1,6,y+4,w,y+6,w,b-2,w-2,b,0,b)
   if(n==0)l(3,y+3,4,y+3)
   else if(n<7)l(4,y+2,4,y+3)
   else l(3,y+3,4,y+2,5,y+3)
   if(n>2)l(w-3,y+6,w-2,y+6)
   if(n>0)l(2,b+1,4,b+1)
  })
  if(n<=1)line(-1,12,1,12)
  else if(n<5)line(-2,y+6,-1,y+7,1,y+7,2,y+6)
  else {
   const d=n-3
   line(-3,y+6,3,y+6,2,y+6+d-1,1,y+6+d,-1,y+6+d,-2,y+6+d-1,-3,y+6)
   if(n>6)line(-1,y+5+d,1,y+5+d)
  }
 }
 return [...dots].sort((a,b)=>a-b)
}
