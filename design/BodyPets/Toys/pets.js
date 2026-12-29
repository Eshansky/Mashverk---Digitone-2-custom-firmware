function sprite(kind,v){
 const dots=new Set(), n=Math.round(v*8/127);
 function dot(x,y){x+=10;if(x<0||x>20||y<0||y>16)throw Error([kind,n,x,y]);dots.add(y*21+x)}
 function line(...arr){for(let j=2;j<arr.length;j+=2){
  let [x,y,a,b]=arr.slice(j-2,j+2),d=Math.max(Math.abs(x-a),Math.abs(y-b),1)
  for(let k=0;k<=d;k++)dot(Math.round(x+(a-x)*k/d),Math.round(y+(b-y)*k/d))
 }}
 function mirror(fn){for(let s of [-1,1])fn((...p)=>line(...p.map((a,i)=>i%2?a:s*a)),(x,y)=>dot(s*x,y))}
 if(kind===0){
  mirror(l=>{l(0,8,7,8,5,16,0,16);l(3,8,2,16)})
  if(n>=1)line(-6,8,-6,7,-5,6,-3,6,-2,7)
  if(n>=2)line(0,8,1,7,2,7,3,6,5,6,6,7,6,8)
  if(n>=3)line(-3,6,-2,5,0,5,1,6)
  if(n>=4)line(1,5,2,4,4,4,5,5)
  if(n>=5)line(-6,6,-6,5,-5,4,-4,4)
  if(n>=6)line(-4,4,-3,3,-3,2,-2,1,0,1,1,2,1,3)
  if(n>=7)mirror(l=>{let x=n+1;l(x-1,9-n,x,9-n,x,10-n,x-1,10-n)})
 }else if(kind===1){
  const r=2+n*.5,w=Math.round(r*.92),c=12-r
  for(let i=0;i<120;i++){let a=i*Math.PI/60;dot(Math.round(Math.sin(a)*w),Math.round(c+Math.cos(a)*r))}
  if(n>4)line(-Math.round(w)+2,Math.round(c)-1,-Math.round(w)+3,Math.round(c)-2)
  line(-1,13,1,13);line(0,14,1,15,0,16)
 }else if(kind===2){
  line(-10,1,10,1);line(-9,2,-9,15,9,15,9,2)
  let y=9-Math.round(n*.75),x=Math.round(n*.75)-3,b=y+4
  for(let i=-8;i<=8;i++)dot(i,y+((i+n+9)%6<2?1:0))
  line(x-2,b,x-1,b-1,x+1,b-1,x+2,b,x+1,b+1,x-1,b+1,x-2,b)
  line(x-2,b,x-4,b-1,x-4,b+1,x-2,b);dot(x,b)
  if(n>3){dot(x+4,b-1);line(6,14,6,12,7,11);line(6,14,4,12)}
  if(n>5)line(-6,14,-5,13,-4,14)
 }else{
  let y=6-Math.round(n*.75)
  mirror((l,p)=>{l(0,y,2,y+2,3,y+5,3,y+9,0,y+9);l(3,y+6,5,y+8,5,y+10,3,y+9);l(0,y+3,1,y+4,0,y+5)})
  if(n)mirror(l=>l(2,y+10,0,16))
  if(n>3)mirror(l=>l(8,10-n%4,8,13-n%4))
  if(n>6){line(-9,2,-7,2);line(-8,1,-8,3);dot(6,3)}
 }
 return [...dots].sort((a,b)=>a-b)
}
