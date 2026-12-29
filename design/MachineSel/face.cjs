'use strict'
const fs=require('fs'),path=require('path'),zlib=require('zlib')
const out=__dirname,R=require('./native.json')
class LCD{
 constructor(w=128,h=64){this.w=w;this.h=h;this.a=new Uint8Array(w*h)}
 put(x,y,v=1){x=Math.round(x);y=Math.round(y);if(x<0||x>=this.w||y<0||y>=this.h)throw Error([x,y,this.w,this.h]);const i=y*this.w+x;this.a[i]=v===2?1-this.a[i]:v;return this}
 fill(x,y,w,h,v=1){for(let j=0;j<h;j++)for(let i=0;i<w;i++)this.put(x+i,y+j,v);return this}
 ln(a,b,c,d,v=1){const n=Math.max(Math.abs(c-a),Math.abs(b-d))||1;for(let i=0;i<=n;i++)this.put(a+(c-a)*i/n,b+(d-b)*i/n,v);return this}
 path(a,v=1){for(let i=2;i<a.length;i+=2)this.ln(...a.slice(i-2,i+2),v);return this}
 box(x,y,w,h,v=1){return this.path([x,y,x+w-1,y,x+w-1,y+h-1,x,y+h-1,x,y],v)}
 rect(x,y,w,h,r=1,v=1){return this.path([x+r,y,x+w-1-r,y,x+w-1,y+r,x+w-1,y+h-1-r,x+w-1-r,y+h-1,x+r,y+h-1,x,y+h-1-r,x,y+r,x+r,y],v)}
 pts(a,x=0,y=0,v=1){for(const [i,j] of a)this.put(i+x,j+y,v);return this}
 txt(s,cx,y,f='title',v=1,center=true){let a=R[f][s],w=Math.max(...a.map(p=>p[0]))+1;return this.pts(a,cx-(center?w>>1:0),y,v)}
 rows(){return Array.from({length:this.h},(_,i)=>[...this.a.slice(i*this.w,i*this.w+this.w)].map(v=>v?'#':'.').join(''))}
 stamp(a,x,y,v=1){if(a instanceof LCD)a=a.rows();for(let j=0;j<a.length;j++)for(let i=0;i<a[j].length;i++)if(a[j][i]==='#')this.put(x+i,y+j,v);return this}
 ellipse(cx,cy,rx,ry,v=1){let l;for(let i=0;i<=100;i++){const t=i*Math.PI/50,r=[Math.round(cx+rx*Math.cos(t)),Math.round(cy+ry*Math.sin(t))];if(l)this.ln(...l,...r,v);l=r}return this}
}
function led(q,x,y){q.fill(x-1,y-2,3,5).fill(x-2,y-1,5,3)}
function star(q,x,y){q.fill(x-2,y,5,1).fill(x,y-2,1,5)}
function jack(q,x,y){q.rect(x-2,y-2,5,5)}
function palm(q,x,y){
 q.fill(x-6,y-2,13,8,0)
 q.path([x-6,y+1,x-6,y-1,x-4,y-3,x+4,y-3,x+6,y-1,x+6,y+2,x+4,y+4,x-4,y+4,x-6,y+2,x-6,y])
 q.path([x-3,y+1,x-3,y+3,x-2,y+4]).path([x+1,y+1,x+1,y+3,x+2,y+4])
}
function finger(q,x,y){
 // extended index, curled fingers and a little thumb
 q.fill(x-4,y-3,15,10,0)
 q.path([x-4,y+3,x-4,y,x-1,y-3,x+7,y-3,x+9,y-1,x+9,y+3,x+7,y+5,x+3,y+5,x+2,y+6,x+2,y+12,x+1,y+13,x-1,y+13,x-2,y+12,x-2,y+5,x-4,y+3])
 q.path([x+2,y+5,x+2,y+2]).path([x+5,y+2,x+5,y+4,x+6,y+5])
}
function peek(b,blink=false){
 let q=new LCD()
 // Native track controls and page indicator have their own draw pass.
 q.pts(R.bypass.filter(([x])=>x<18||x>121))
 q.fill(28,35,87,1);jack(q,26,35);jack(q,116,35)
 if(!b){
  // Two swept horns. The pupils point to YES.
  q.path([52,32,52,26,54,22,57,19,61,17,66,16,76,16,82,17,86,20,89,24,90,28,90,32])
  q.path([54,22,51,20,49,16,49,12,53,15,58,16,59,18]).path([83,18,85,16,90,15,93,12,93,16,91,20,88,22])
  q.ln(52,19,54,16).ln(88,16,90,19)
  q.path([66,16,65,13,70,15,73,12,74,16])
  for(let x of [62,79]){
   if(blink)q.path([x-4,26,x-1,27,x+1,27,x+4,26])
   else{
    q.rect(x-4,20,9,10,2).fill(x-3,21,7,8).fill(x-4,22,9,6)
    q.fill(x-3,24,5,5,0).fill(x-4,25,1,3,0).put(x-2,25)
   }
  }
  q.path([65,30,67,31,74,31,76,30]).path([67,32,68,33,69,31]).path([72,31,73,33,74,32])
  q.fill(56,30,3,1).fill(82,30,3,1)
  star(q,41,24);star(q,102,19);q.put(108,24).put(38,18)
 }else{
  q.path([51,31,52,23,52,13,53,12,62,18,68,17,74,17,80,18,89,12,90,13,90,23,91,31])
  q.path([55,20,55,16,58,19]).path([84,19,87,16,87,20])
  for(let x of [67,71,75])q.fill(x,18,2,x==71?4:2)
  for(let x of [62,80]){
   if(!blink){q.rect(x-3,23,7,6,1).fill(x-2,23,5,5).fill(x-2,25,3,4,0).put(x-1,26)}
   else q.path([x-3,27,x,25,x+3,27])
  }
  q.fill(69,27,5,1).fill(70,28,3,1).path([66,30,67,31,69,31,71,29,73,31,75,31,76,30])
  for(let d of [-1,1]){q.ln(71+d*15,28,71+d*25,26).ln(71+d*16,30,71+d*25,31)}
  star(q,40,19);star(q,101,16);q.put(46,15)
 }
 palm(q,88,35);finger(q,47,35)
 q.txt('BYPASS',71,42)
 q.fill(38,52,19,9).txt('YES',47,54,'title',0).txt('SELECT FX',62,54,'title',1,false)
 return q
}
function sprite(s,b){
 let q=new LCD(34,22)
 if(s=='bypassMenu'){
  q.ln(0,15,33,15)
  if(!b){
   q.path([6,13,6,9,9,6,13,5,21,5,25,6,28,9,28,13])
   q.path([7,8,5,5,5,2,9,5,11,5]).path([23,5,25,5,29,2,29,5,27,8])
   for(let x of [12,21])q.rect(x-2,7,5,6,1).fill(x-1,8,3,4).fill(x-2,10,3,2,0)
   q.ln(15,13,18,13).put(16,14)
  }else{
   q.path([7,14,7,2,13,6,17,5,21,6,27,2,27,14])
   for(let k of [12,22])q.fill(k-1,8,3,3).put(k-1,10,0)
   q.path([15,12,17,11,19,12]).fill(16,10,3,1)
   q.ln(9,11,2,9).ln(9,12,3,13).ln(25,11,32,9).ln(25,12,31,13)
  }
  for(let x of [6,22])q.fill(x,14,6,3,0).rect(x,13,6,5).fill(x+2,16,1,2)
  q.fill(7,17,3,4,0).path([7,16,7,20,8,21,9,20,9,17])
 }else if(s=='reverse'){
  if(!b){
   q.path([3,4,28,4,31,7,31,9]).path([7,0,3,4,7,8]).path([8,0,4,4,8,8])
   for(const [i,v]of [1,2,1,3,2,4,2,4,6,3,5,7,6,2,1].entries())q.fill(2+2*i,14-v,1,2*v+1)
  }else{
   q.path([4,4,24,4,28,5,31,8,32,11,32,14,30,18,26,20,6,20])
   q.path([8,0,4,4,8,8]).path([9,0,5,4,9,8])
   for(let x of [7,17])for(let i=0;i<8;i++){let h=Math.round(5*i/7);q.fill(x+i,12-h,1,2*h+1)}
  }
 }else if(s=='CHIP'){
  if(!b){
   q.rect(6,2,22,18,1).rect(8,4,18,14,1)
   for(let i=0;i<4;i++)for(let x of [2,28])q.fill(x,4+i*4,4,2)
   for(let i=0;i<4;i++)for(let y of [0,20])q.fill(10+i*4,y,2,2)
   for(let x of [12,20])q.fill(x,7,2,4)
   q.path([13,13,15,15,18,15,20,13])
  }else{
   q.path([8,20,8,1,9,0,24,0,25,1,25,17,21,21,9,21,8,20])
   q.rect(10,2,14,10).fill(13,5,2,3).fill(19,5,2,3).fill(15,9,4,1)
   q.fill(11,15,5,1).fill(13,13,1,5).fill(21,13,2,2).fill(18,15,2,2)
   q.fill(15,19,4,1)
   star(q,3,6);star(q,30,13);q.put(5,11).put(28,8)
  }
 }else if(s=='CZ'){
  if(!b){
   for(let v=3;v>=0;v--){
    const dx=v,dy=v*4
    const pts=[0,7,4,7,6,6,10,1,12,0,14,0,17,2,23,8,25,9,28,9,30,8]
    for(let i=0;i<pts.length;i+=2){pts[i]+=dx;pts[i+1]+=dy}
    q.path(pts)
   }
  }else{
   const p=[0,0,9,5,9,15,0,20,-9,15,-9,5,0,0]
   for(let i=0;i<2;i++){const cx=10+13*i
    q.path(p.map((v,k)=>v+(k%2?1:cx)))
    q.path([cx-9,6,cx,11,cx+9,6]).ln(cx,11,cx,21)
   }
  }
 }else if(s=='WEST'){
  if(!b){
   q.ellipse(22,8,7,7)
   q.fill(10,9,24,13,0)
   q.path([0,17,10,6,21,18]).path([16,14,20,10,29,19]).path([25,13,29,10,33,15])
   q.path([6,11,10,12,12,10,15,11])
   q.ln(0,19,31,19).ln(7,21,20,21).ln(26,21,28,21)
   q.ln(21,7,27,7).ln(24,5,28,5)
  }else{
   for (const [x,y] of [[4,5],[16,3],[29,5],[16,13]]){
    q.rect(x-3,y-3,7,7,2).fill(x-1,y-1,3,3)
   }
   q.path([4,6,4,15,6,18,9,19,12,18,16,14]).path([16,4,20,8,22,11,22,16,24,18,27,18,29,16,29,6])
   q.fill(9,4,3,1).fill(22,4,3,1)
  }
 }else if(s=='MIDI'){
  if(!b){
   q.ellipse(16,10,10,10)
   q.fill(14,20,5,1,0).path([14,20,14,17,18,17,18,20])
   for(let [x,y] of [[10,11],[12,6],[16,4],[21,6],[23,11]])q.fill(x-1,y-1,2,2)
   for(let d of [-1,1]){q.fill(15+d*14,10,3,1).ln(16+d*13,6,16+d*15,5).ln(16+d*13,14,16+d*15,15)}
  }else{
   q.rect(1,4,31,15,1)
   for(let x=5;x<=29;x+=4)q.ln(x,5,x,17)
   for(let x of [5,9,17,21,25])q.fill(x-1,4,3,8)
   q.path([2,2,5,2,5,0,9,0,9,2,12,2,12,0,13,0,13,2,18,2,18,0,23,0,23,2,26,2,26,0,27,0,27,2,30,2])
  }
 }
 return q
}
module.exports={LCD,peek,sprite,led,R}
