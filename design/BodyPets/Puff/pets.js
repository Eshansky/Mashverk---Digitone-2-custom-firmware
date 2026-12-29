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
  let w=6+Math.floor(n/2),b=13+Math.round(n*3/8)
  mirror((l,p)=>{
   l(0,3,2,3,3,2,3,1,5,1,6,2,6,4,5,5,5,7)
   l(5,7,w-1,8,w,10,w,b-2,w-2,b,4,b,2,b-1,0,b-1)
   l(3,6,3,7);p(0,8);l(0,9,1,10,2,10)
   if(n>=4)l(w-3,11,w-2,11)
  })
 }else{
  let r=3+Math.floor(n/2),h=2+Math.ceil(n/2)
  oval(1,8,r,h)
  line(1-r,8,-10,6,-10,10,1-r,8)
  line(r+1,8,r+2,8)
  dot(r-1,n<2?8:7)
  if(n>=2)line(-2,8,-1,7,0,8,-1,9)
  if(n>=3)for(let s of [-1,1]){
    line(1,8+s*h,1,8+s*(h+2))
    for(let d of [-1,1])line(1+d*Math.round(r*.7),8+s*Math.round(h*.7),1+d*(Math.round(r*.7)+1),8+s*(Math.round(h*.7)+1))
  }
  if(n>=6){dot(2,5);dot(4,10);dot(1,11)}
 }
 return [...dots].sort((a,b)=>a-b)
}
