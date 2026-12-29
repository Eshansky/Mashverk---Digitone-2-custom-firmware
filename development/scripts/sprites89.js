 if(k===5){
  // A pixel dropout travels from the right cheek up to the face.
  ring(10,8,8)
  const l=round(1.35*a)
  for(const x of [7,13]){
   if(v<85)block(x-1,4+l,2,3-l)
   else {line(x-1,4,x+1,6);line(x+1,4,x-1,6)}
  }
  for(let x=-4;x<=4;x++)dot(10+x,round(10+2*(1-2*a*a)*(1-x*x/8)))
  for(const pt of [...px]){
   const x=pt%21,y=pt/21|0
   let q=(y*5+x*3)%11
   if((x>=14||y>12||v>109&&x>=11) && v>0 && v>=15+9*q+(18-x)*4+Math.max(0,7-y)*3){
    dot(x,y,0)
    if(q%3!==1)dot(Math.min(20,x+1+Math.floor(v/47)),Math.min(16,y+q%3+Math.floor(v/64)))
   }
  }
  return px
 }
 if(k===6){
  const u=Math.min(5,round(v/25))
  const y=5-u
  // Snowdrift, snowman in a top hat, twig arms and a scarf.
  line(0,16,2,15,4,15,5,16);line(14,16,16,15,19,15,20,16)
  const snow=(x0,y0,rows)=>rows.forEach((s,j)=>[...s].forEach((ch,i)=>{if(ch==='X'&&y0+j<=16)dot(i+x0,j+y0)}))
  snow(4,y,['....XXXXX....','....XXXXX....','..XXXXXXXXX..','...X.....X...','...X.X.X.X...','...X...XXXXX.','...X.....X...','....X...X....','..XXXXXXXXX..','..X.....X.X..','.X....X..X.X.','.X.......X.X.','X.....X.....X','X...........X','.X....X....X.','..X.......X..','...XXXXXXX...'])
  if(u>=2){line(4,11+y,1,8+y);dot(1,7+y);dot(2,8+y);line(16,11+y,19,8+y);dot(19,7+y);dot(18,8+y)}
  for(let j=0;j<Math.ceil(v/16);j++)dot([2,17,5,20,0,16,3,19][j],(j*7+Math.floor(v/6))%6)
  return px
 }
 if(k===7){
  // Pendulum and sliding weight. Input is a note index.
  let t=Math.min(10,v)
  line(4,14,8,1,12,1,16,14,4,14)
  block(3,15,15,2)
  const dx=[-8,-6,-4,-2,0,2,4,6,8,9,0][t]
  const end=round(13-Math.sqrt(169-dx*dx))
  line(10,13,10+dx,end)
  const w=(t===10?.42:.78-t*.041)
  block(9+round(w*dx),12+round(w*(end-13)),3,3)
  if(t===10){line(2,5,0,3);line(18,5,20,3);line(3,3,2,1);line(17,3,18,1)}
  return px
 }
