/* 128 × 64 PERF prototypes. 21 × 17 per encoder. No firmware writes. */
const names=['FILT','TAIL','DUB','WASH','BRK'];
const longNames=['DJ Filter','Amp Tail','Delay Send','Reverb Send','Master Brake'];
const choices=[
 ['Спектр','Песочные часы','Динамик','Туча','Винил'],
 ['Глаз','Кот','Утята','Стиралка','Парашют']
];
const first=[0,0,0,0,0], second=[1,1,1,1,1];
const clamp=(v,l,h)=>Math.min(h,Math.max(l,v));
function sprite(variant,k,v){
 const px=new Set(), round=Math.round, div=k<2?126:127;
 const a=(v+(k<2?63:0))/div, n=round(a*16);
 function dot(x,y,c=1){
  x=round(x);y=round(y);
  if(x<0||x>=21||y<0||y>=17)throw Error('sprite '+[variant,k,v,x,y]);
  const j=x+21*y;
  if(c)px.add(j);else px.delete(j)
 }
 function line(...arr){
  for(let i=2;i<arr.length;i+=2){
   const [x,y,X,Y]=arr.slice(i-2,i+2), d=Math.max(1,Math.abs(X-x),Math.abs(Y-y));
   for(let j=0;j<=d;j++)dot(x+(X-x)*j/d,y+(Y-y)*j/d)
  }
 }
 function block(x,y,w,h,ink=1){
  for(let i=0;i<w;i++)for(let j=0;j<h;j++)dot(x+i,y+j,ink)
 }
 function oval(x,y,rx,ry,c=1){
  for(let u=-ry;u<=ry;u++)for(let t=-rx;t<=rx;t++)
   if(t*t/(rx+.25)**2+u*u/(ry+.25)**2<=1)dot(x+t,y+u,c)
 }
 function ring(x,y,r){
  for(let i=0;i<=r*.7072;i++){
   let d=round(Math.sqrt(r*r-i*i));
   for(let j of [-1,1])for(let s of [-1,1]){
    dot(x+s*d,y+j*i);dot(x+s*i,y+j*d)
   }
  }
 }
 const stamp=(x,y,s)=>s.forEach((row,j)=>[...row].forEach((ch,i)=>{if(ch==='X')dot(x+i,y+j)}));
 const side=(f)=>[-1,1].forEach(s=>f((...q)=>line(...q.map((x,i)=>i%2?x:10+x*s))));
 if(variant===0){
  if(k===0){
   // Spectrum has a marked corner and an unambiguous low / high side.
   let t=Math.abs(v)/63, cut=v>0?round(t*17):18-round(t*17);
   let h=[5,9,12,8,6,9,7,5,3,2];
   for(let b=0;b<10;b++){
    let x=b*2+1,dist=v>0?x-(cut+1):cut+1-x;
    let height=v===0?h[b]:clamp(h[b]+(Math.abs(dist)<2?2:0)+Math.min(0,dist*3),0,12);
    if(height)block(x,15-height,1,height);else dot(x,14)
   }
   if(v)line(cut,0,cut+1,1,cut+2,0),dot(cut+1,0);
   else line(9,0,11,0);
   line(0,16,20,16);
  }else if(k===1){
   line(3,0,17,0);line(3,16,17,16);
   side(L=>L(5,1,5,4,1,8,5,12,5,15));
   let rem=round(4*a),bottom=4-rem;
   for(let j=0;j<rem;j++)block(10-j,5-j,1+j*2,1);
   if(a>0&&a<1){dot(10,7);dot(10,9+(n%3))}
   for(let j=0;j<bottom;j++)block(7+j,14-j,7-j*2,1)
  }else if(k===2){
   line(1,5,4,5,9,0,9,16,4,11,1,11,1,5);
   block(3,6,2,5);
   for(let m=0;m<3;m++){
    const r=[2,4,7][m],x=[12,16,20][m];
    if(!v&&m===0){dot(x-1,8);continue}
    const h=clamp(round((a*3-m)*r*1.6),0,r);
    if(h)for(let y=-h;y<=h;y++)dot(x-round(y*y*(r>5?.074:.12)),8+y)
   }
  }else if(k===3){
   line(3,9,2,9,0,7,0,5,2,3,5,3,8,0,12,0,15,3,15,4,17,4,18,5,19,5,20,6,20,7,18,9,3,9);
   line(7,4,9,2,10,2);
   for(let x=0;x<5;x++){
    let amt=clamp(round(17*a)-[3,9,0,12,6][x],0,5);
    if(!amt)continue;
    let y=11+((n+x*5)%4);
    line(3+x*4,y,2+x*4,y+1);
    if(amt>=4)dot(3+x*4,y<13?y+3:y-2)
   }
   if(v===127)for(let x=1;x<19;x+=3)line(x,16,x+1,16)
  }else{
   // Record and moving pickup.
   ring(8,8,8);ring(8,8,3);dot(8,8);
   for(let side of [0,Math.PI]){
    let t=-.85+side+a*Math.PI*2.15;
    for(let i=4;i<=6;i++)dot(8+i*Math.sin(t),8-i*Math.cos(t));
    for(let i=5;i<=6;i++)dot(8+i*Math.sin(t+.46),8-i*Math.cos(t+.46))
   }
   block(18,0,3,3);
   let x=18-round(7*a),y=13-round(3*a);
   line(19,3,19,7,x,y);
   block(x-1,y,3,2);
   if(v===127){block(3,3,11,11,0);block(5,5,2,7);block(9,5,2,7)}
  }
 }else{
  if(k===0){
   // An open eye at zero. Direction and opening both follow the cutoff.
   let t=Math.abs(v)/63, h=6-round(2*t),offset=round(v*4/63);
   for(let x=-10;x<=10;x++){
    let d=round(h*(1-(x/10)**2));
    dot(10+x,9-d);dot(10+x,9+d)
   }
   for(let x of [-6,0,6]){
    let y=9-round(h*(1-(x/10)**2));line(10+x,y-1,10+x+Math.sign(x),y-3)
   }
   let r=round(3-t);
   oval(10+offset,9,r,r);dot(10+offset-1,8,0)
  }else if(k===1){
   // A stationary cat and a separate, curling tail.
   stamp(0,0,[
    '.X.......X',
    '.XX.....XX',
    '.X.XXXXX.X',
    '.X.......X',
    'X.........X',
    'X..X...X..X',
    'X..X...X..X',
    '.X...X...X.',
    '..XX...XX..',
    '...XXXXX...',
    '...X....X..',
    '..X.....X..',
    '..X.....X..',
    '..X.X.X.X..',
    '.X..X.X..X.',
    '.XXXXXXXXX.'
   ]);
   let path=[[9,13],[10,14],[11,14],[12,14],[13,13],[14,12],[14,11],[14,10],[14,9],[15,8],[16,8],[17,8],[18,7],[18,6],[18,5],[17,4],[16,4],[15,4],[14,3],[14,2],[15,1],[16,1],[17,1]];
   let count=3+round(a*20);
   for(let i=0;i<count;i++){
    let [x,y]=path[i];dot(x,y);dot(x+1,y);
    if(i>0&&y===path[i-1][1])dot(x,y+1)
   }
   if(v>51){block(2,5,7,2,0);line(2,6,3,5,4,6);line(6,6,7,5,8,6)}
  }else if(k===2){
   // Echo flock.
   stamp(0,2,['...XXX','..X...X','..X.X.X','XXX...X','..XX..X','...X..X...X','..X....XXX.X','..X..XX....X','..X....X..X','...X.....X','....XXXXX']);
   if(v>=8)stamp(14,7-((n>>1)%2),['..XX','.X..X','XX..X.X','.X..XXX','.X...X','..XXX']);
   if(v>=60)stamp(10,0,['.XXX','.X.X','XX.XX.X','.X...X','..XXX']);
   if(v>=108)line(18,1,20,1),line(19,0,19,2);
   for(let x=0;x<21;x++)if((x+n)%6<4)dot(x,15-((x+n)%6===1?1:0))
  }else if(k===3){
   line(3,0,17,0,18,1,18,15,17,16,3,16,2,15,2,1,3,0);
   line(2,3,18,3);line(4,1,7,1);dot(13,1);dot(16,1);
   ring(10,9,4);
   let y0=14-round(a*7);
   for(let x=-4;x<=4;x++){
    let y=y0+round(Math.sin(x*1.1-n*.8)*.9);
    for(let j=y;j<=12;j++)if(x*x+(j-9)**2<=9)dot(10+x,j)
   }
   const t=2.3+a*8;
   for(let i=0;i<5;i++){
    const x=round(10+2.5*Math.cos(t+i*.28)),y=round(9+2.5*Math.sin(t+i*.28));
    dot(x,y,+!px.has(x+y*21))
   }
   if(v>65){dot(10,11,0);dot(8,10,0)};if(v>110){dot(11,8,0);dot(12,9,0)}
  }else{
   // Speed lines fade as the canopy catches the air.
   const span=3+round(a*7), top=3-round(a*3);
   let before=7;
   for(let x=-span;x<=span;x++){
    let y=top+round((7-top)*(1-Math.sqrt(Math.max(0,1-(x/span)**2))));
    if(x>-span)line(x+9,before,x+10,y);before=y;
    if(x===0&&span>=5)line(10,y,10,6)
   }
   let rib=round(.4*span);
   for(let x of [-span,-rib,rib,span])line(10+x,7,10+Math.sign(x),12);
   for(let x=-span;x<=span;x++)dot(10+x,7-round(Math.abs(Math.cos(Math.PI*1.5*x/span))));
   block(8,12,5,5);block(9,13,3,3,0);
   if(n<10){line(1,2,1,5);line(19,3,19,6)}
   if(n<5){line(4,0,4,3);line(16,0,16,2)}
  }
 }
 return px;
}

// Same cell centres, label baselines and native 1-bit glyphs as SYN.
function screenPixels(variants,values,k=-1,tab=0,mask=65535){
 const s=new Set()
 const put=(x,y,c=1)=>{
  if(x<0||x>=128||y<0||y>=64)throw Error('screen '+[x,y])
  const p=y*128+x;
  if(c===1)s.add(p);else if(c===0)s.delete(p);else s.has(p)?s.delete(p):s.add(p);
 }
 function r(x,y,w,h,fill=1,c=1,chamfer=0){
  for(let i=0;i<w;i++)for(let j=0;j<h;j++){
   const a=i===0||i===w-1,b=j===0||j===h-1;
   if((fill||a||b)&&!(chamfer&&a&&b))put(x+i,y+j,c)
  }
 }
 function text(name,cx,y,col=1){
  const t=fonts[name];if(!t)throw Error('text '+name);
  let min=cx-Math.floor((Math.max(...t.map(p=>p[0]))+1)/2);
  for(let [a,b] of t)put(min+a,y+b,col)
 }
 r(0,0,15,10,1,1,1);text('#A01',7,2,0)
 if(k>=0&&!tab){
  r(17,0,111,10,1,1,1);
  const title='@'+longNames[k],w=Math.max(...fonts[title].map(p=>p[0]))+1;
  text(title,19+(w>>1),2,0)
 }else{
  text(!tab?'#PERFORM':'#TRACKS',39,0);
  r(90,0,38,10,1,1,1);
  for(let b=0;b<3;b++)r(92,3+b*2,6,1,1,0)
  ;['...X.X','..X.X.','.X..X.','.X.X.X','X....X','XXXXXX'].forEach((row,y)=>[...row].forEach((v,x)=>{if(v==='X')put(101+x,y+2,0)}))
  text('#120.0',117,2,0);
 }
 if(tab){
  for(const p of fonts.included){
   let x=p%128,y=p>>7;
   if(y<21||y>49){s.add(p);continue}
   let i=((x-5)/15|0)+(y>=37?8:0);
   if(mask&(1<<i))s.add(p)
  }
  for(const p of fonts.excluded){
   let x=p%128,y=p>>7;if(y<21||y>49)continue
   let i=((x-5)/15|0)+(y>=37?8:0);
   if(!(mask&(1<<i)))s.add(p)
  }
 }else{
  r(0,13,15,24,0,1,1);text('#SYN',7,15);
  r(7,24,1,9);r(5,32,5,1);put(6,25);put(5,26);
  for(let j=0;j<5;j++){r(0,40+4*j,2,1);r(13,40+4*j,2,1)}
  r(4,40,7,17,0,1,1);r(6,45,3,10);text('LEV',7,59)
  for(let i=0;i<8;i++){
   let x=33+26*(i%4),y=i<4?12:39
   if(i>=5){
    for(let d=-8;d<=8;d+=2){
     put(x+d,y);put(x+d,y+16);put(x-8,y+8+d);put(x+8,y+8+d)
    }
    continue
   }
   for(let p of sprite(variants[i],i,values[i]))put(x-10+p%21,y+(p/21|0))
   text(i===k?(k<2&&values[i]>0?'+':'')+values[i]:names[i],x,y+20)
  }
 }
 for(let i=0;i<2;i++){
  if(i===tab)r(125,29+i*7,3,3);
  else put(126,30+i*7)
 }
 return s
}
const example=[-29,31,96,83,56]
function tour(){
 const out=[];let v=[...example], mask=0xffff
 const snap=(ms,k=-1,tab=0)=>out.push({ms,k,tab,mask,v:[...v]})
 snap(1150)
 for(let k=0;k<5;k++){
  const path=k<=1?[0,-63,63,example[k]]:[0,127,example[k]]
  v[k]=path[0];snap(120,k)
  for(let j=1;j<path.length;j++){
   const n=Math.max(4,Math.round(Math.abs(path[j]-path[j-1])/8))
   for(let l=1;l<=n;l++){
    v[k]=Math.round(path[j-1]+(path[j]-path[j-1])*l/n);
    snap(l===n?190:65,k)
   }
  }
  snap(410)
 }
 snap(420,-1,1)
 for(let t of [1,3,7,10,12,13]){mask^=1<<t;snap(140,-1,1)}
 snap(750,-1,1);snap(650)
 return out
}
