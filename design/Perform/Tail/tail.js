// Local PERF preview. 'a' maps -63 .. +63 to 0 .. 1.
 if(k===1 && variant>=2){
  if(variant===2){
   // A racing star with three wake lines.
   const x=round(10*a),y=5-round(4*a);
   const streak=(start,end,h,drop)=>{
    if(start>end)return;
    for(let i=start;i<=end;i++){
     let t=(end-i)/Math.max(1,end-start);
     dot(i,y+h+round(drop*t*t))
    }
   }
   if(a>.08)streak(0,x-2,4,round(3*a));
   if(a>.14)streak(1,x,6,round(4*a));
   if(a>.24)streak(3,x,8,round(4*a));
   if(a>.3)dot(x-3,y+1);
   if(x>=7){line(x-6,y,x-6,y+2);line(x-7,y+1,x-5,y+1)}
   if(a>.8){dot(x+4,y+12);dot(x+7,y+11)}
   stamp(x,y,[
    '.....X.....',
    '....X.X....',
    '....X.X....',
    'XXXX...XXXX',
    '.X.......X.',
    '..X.....X..',
    '...X...X...',
    '..X..X..X..',
    '..X.X.X.X..',
    '..XX...XX..'
   ])
  }
  if(variant===3){
   // Signed TAIL. Reflect the full icon, including end stop and notches.
   // Split each extra pixel of extension between tape end and moving housing.
   let sign=Math.sign(v)||1,dist=Math.abs(v),len=v?1+round(9*(dist-1)/62):0;
   let cx=10-sign*Math.floor(len/2);
   const p=(x,y)=>dot(cx+sign*x,y)
   const L=(...q)=>line(...q.map((z,i)=>i%2?z:cx+sign*z))
   L(-5,5,-3,3,3,3,5,5,5,12,4,13,-4,13,-5,12,-5,5);
   L(-2,1,2,1);ring(cx,8,3);
   if(v) L(-1,8,1,8);else p(0,8);
   if(v>0)L(0,7,0,9);
   if(len){
    L(5,9,5+len,9,5+len,14);
    L(5,13,5+len,13);
    for(let i=2;i<len;i+=2){p(5+len-i,10);if(i%4===0)p(5+len-i,11)}
   }
  }
  if(variant===4){
   // Dachshund. Stationary muzzle, expanding body, moving tip.
   let h=10+round(a*8),w=round(2*Math.sin(a*4*Math.PI));
   stamp(0,1,[
    '....XXXX..',
    '...X....X.',
    '...X..XX.X',
    'XXXX.X.X.X',
    'XX...X.X.X',
    '.XXXX..XX.',
    '....X.....',
    '....X.....'
   ])
   line(8,7,h-1,7,h,8,h,14,h-2,14,h-2,12,6,12,6,14,4,14,4,8)
   line(h,8,h+1,7,h+2,5+w);
   if(a>.65)line(2,7,2,8);
   line(4,9,7,9)
  }
  if(variant===5){
   // Cheese pull. Sliding layer and hanging strands.
   let h=round(8*a),y=8-h;
   line(1,y+5,13,y+1,15,y,17,y,19,y+2,19,y+5,18,y+6,2,y+6,1,y+5);
   line(14,y+1,16,y+3,16,y+5);
   block(10,y+3,2,2);dot(7,y+4);dot(14,y+4);
   line(0,14,2,16,18,16,20,14);
   if(h>0){
    line(4,y+6,4,14,5,14,6,y+6);
    line(12,y+6,13,14,15,14,14,y+6)
    let d=Math.min(14,y+6+round(h*.5));
    line(8,y+6,9,d,10,y+6);
    if(h>6)dot(9,13)
   }
  }
  if(variant===6){
   // A damped oscillation. The first lobe is constant, the rest rings out.
   let end=4+round(16*a),q=0;
   for(let x=0;x<=20;x++){
    let amp=Math.max(0,1-Math.max(0,x-1)/(end-1))
    let y=round(8-Math.sin(x*Math.PI/3)*8*amp);
    if(x===0)dot(0,y);else line(x-1,q,x,y);
    q=y
   }
   if(end===20)end=19;line(end-1,0,end,1);dot(end,0);if(end<20){dot(end+1,0)}
   line(end-1,16,end,15);dot(end,16);if(end<20){dot(end+1,16)}
  }
  return px
 }
