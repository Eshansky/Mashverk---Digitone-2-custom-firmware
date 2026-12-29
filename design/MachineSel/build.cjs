const {LCD,peek,sprite,led,R}=require('./face.cjs'),fs=require('fs'),z=require('zlib'),assert=require('assert')
const keys=['bypass','bypassMenu','reverse','CHIP','CZ','WEST','MIDI']
const seq=['OP-4','WAVE','CHIP','CZ PHASE','WEST','EP-73','TWIN',null,'MIDI']
function synth(name,v){
 const q=new LCD(),idx=seq.indexOf(name=='CZ'?'CZ PHASE':name)
 const start=Math.min(idx-1,seq.length-6)
 q.pts(R.reverse.filter(([x,y])=>y<7))
 for(let j=0;j<6;j++){
  let r=start+j,y=12+8*j,s=seq[r];if(!s){for(let x=48;x<=118;x+=2)q.put(x,y+2);continue}
  q.txt(s,50,y,'row',1,false)
  if(idx==r)led(q,114,y+2);else q.put(114,y+2)
  if(idx==r)q.fill(48,y-1,71,7,2)
 }
 for(let j=8;j<=63;j++)for(let i=123;i<=126;i++)if((i+j)%2)q.put(i,j)
 q.fill(122,20+start*4,6,13,0).box(122,20+start*4,6,13)
 q.path([7,46,6,47,7,48]).path([41,46,42,47,41,48]).fill(20,57,3,3).put(28,58)
 q.txt(v===0&&name==='MIDI'?'SYN':name,24,44,'bold')
 if(v>0)q.stamp(sprite(name,v===2),8,16)
 else if(name==='MIDI')q.pts(R.wave)
 else{let a=R.stock[name];q.stamp(a,25-(a[0].length>>1),27-(a.length>>1))}
 return q
}
function fx(s,v,on=true){
 const pts=R[s=='reverse'&&on?'reverseActive':s]
 const q=new LCD()
 if(!v)return q.pts(pts)
 q.pts(pts.filter(([x,y])=>!(x<45&&y>=10&&y<=42)))
 let y=15+8*((s=='reverse'&&on)?4:0)
 for(const [i,j] of [[-2,-2],[2,-2],[2,2],[-2,2]])q.put(114+i,y+j,2)
 q.stamp(sprite(s,v===2),5,19)
 return q
}
const data=keys.map(k=>[0,1,2].map(v=>k==='bypass'?(v===0?new LCD().pts(R.bypass):peek(v===2)):k==='bypassMenu'||k==='reverse'?fx(k,v):synth(k,v)))
const panel=(idx,v)=>data[idx][v]
function write(name,buf){fs.writeFileSync(__dirname+'/'+name,buf)}
const int=v=>{let a=Buffer.alloc(4);a.writeUInt32BE(v);return a}
function chunk(id,b){const a=Buffer.concat([Buffer.from(id),b]);return Buffer.concat([int(b.length),a,int(z.crc32(a))])}
function png(name,grid,size=4,gap=3){
 const cols=grid[0].length,rows=grid.length,w0=grid[0][0].w,h0=grid[0][0].h,W=(cols*(w0+gap)-gap)*size,H=(rows*(h0+gap)-gap)*size
 const buf=Buffer.alloc((W+1)*H,97)
 for(let y=0;y<H;y++){
  buf[y*(W+1)]=0;const yy=Math.floor(y/size),b=Math.floor(yy/(h0+gap)),v=yy%(h0+gap)
  for(let x=0;x<W;x++){
   const xx=Math.floor(x/size),a=Math.floor(xx/(w0+gap)),u=xx%(w0+gap)
   if(u<w0&&v<h0)buf[y*(W+1)+x+1]=grid[b][a].a[v*w0+u]?248:13
  }
 }
 write(name,Buffer.concat([Buffer.from('89504e470d0a1a0a','hex'),chunk('IHDR',Buffer.concat([int(W),int(H),Buffer.from([8,0,0,0,0])])),chunk('IDAT',z.deflateSync(buf)),chunk('IEND',Buffer.alloc(0))]))
}
png('Bypass.png',[data[0].slice(1)],5)
png('FX.png',[data[1].slice(1),data[2].slice(1)],4)
png('SYN.png',data.slice(3).map(a=>a.slice(1)),4)
png('Compare.png',data,3)
png('Icons.png',[1,2].map(v=>keys.slice(1).map(k=>sprite(k,v===2))),6)
const pack=q=>q.rows().map(s=>s.match(/.{1,4}/g).map(k=>parseInt(k.replaceAll('.','0').replaceAll('#','1').padEnd(4,'0'),2).toString(16)).join('')).join('')
const manifest={keys,data:data.map(g=>g.map(pack)),blink:[false,true].map(k=>pack(peek(k,true))),off:[0,1,2].map(i=>pack(fx('reverse',i,false)))}
eval(fs.readFileSync(__dirname+'/states.cjs','utf8'))
write('screens.json',JSON.stringify(manifest))
if(fs.existsSync(__dirname+'/template.html'))write('MachineSel.html',fs.readFileSync(__dirname+'/template.html','utf8').replace('@@SCREENS@@',JSON.stringify(manifest)))
