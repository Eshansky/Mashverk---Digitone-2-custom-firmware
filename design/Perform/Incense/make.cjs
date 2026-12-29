const fs=require('fs'),{PNG}=require('pngjs'),assert=require('assert').strict
const code=fs.readFileSync('../pixels.js','utf8').replace(' if(variant===0){',()=>fs.readFileSync('sprites.js','utf8')+'\n if(variant===0){')
const fonts=JSON.parse(fs.readFileSync('../type.json'))
const {screenPixels,sprite,example}=Function('fonts',code+'\nreturn {screenPixels,sprite,example}')(fonts)
const V=(i)=>[0,i+2,1,1,0];
const opts=["Шлейф","Завиток","Склон","Хребет"]
const palette=[13,251]
function image(px,w,h,m){
 let p=new PNG({width:w*m,height:h*m})
 for(let y=0;y<h*m;y++)for(let x=0;x<w*m;x++){
  const at=(y*w*m+x)*4,val=palette[+px.has(Math.floor(x/m)+Math.floor(y/m)*w)]
  p.data[at]=p.data[at+1]=p.data[at+2]=val;p.data[at+3]=255
 }
 return PNG.sync.write(p)
}
function paste(dest,x,y,b,w,row){
 for(let p of b)dest.add(x+p%row+(y+Math.floor(p/row))*w)
}
function label(dest,name,x,y,w){
 let p=fonts[name];let left=x-Math.floor((1+Math.max(...p.map(a=>a[0])))/2)
 for(let [a,b] of p)dest.add(left+a+(y+b)*w)
}
const all=new Set()
for(let i=0;i<4;i++){
 let n=new Set()
 for(let v=-63;v<64;v++){
  const icon=sprite(i+2,1,v)
  n.add([...icon].sort((a,b)=>a-b).join(','))
  const a=screenPixels(V(i),[0,v,96,80,54],1),b=screenPixels([0,0,1,1,0],[0,v,96,80,54],1)
  for(let p of [...a,...b]){
   if(p%128>=49&&p%128<70&&p>>7>=12&&p>>7<29)continue
   assert.equal(a.has(p),b.has(p))
  }
 }
 console.log(opts[i],n.size)
 for(let j=0;j<7;j++){
  const v=(j-3)*21
  paste(all,2+j*26,2+i*22,sprite(i+2,1,v),182,21)
 }
}
fs.writeFileSync('steps.png',image(all,182,88,6))

const sharp=require('sharp');
function strip(v) {
 let s=new Set()
 for (let i=0;i<4;i++){
  const x=i*32;
  paste(s,x+6,3,sprite(i+2,1,v),128,21)
  label(s,String(i+1),x+16,23,128)
  if(i)for(let y=4;y<27;y+=2)s.add(128*y+x)
 }
 return s
}
const vals=[0,-7,-14,-21,-28,-35,-42,-49,-56,-63];
const motion=[...vals,...vals.slice(0,-1).reverse(),...vals.slice(1).map(x=>-x),...vals.slice(1,-1).reverse().map(x=>-x)]
const delays=motion.map(v=>v===0?980:Math.abs(v)===63?760:120)
async function gif(name,frames,W,H,scale,delays){
 const w=W*scale,h=H*scale,len=w*h;
 let r=Buffer.alloc(3*frames.length*len,13)
 frames.forEach((s,t)=>{
  for(let p of s){
   let x=p%W,y=p/W|0
   for(let j=0;j<scale;j++){
    const i=3*(t*len+(y*scale+j)*w+x*scale)
    r.fill(251,i,i+3*scale)
   }
  }
 })
 await sharp(r,{raw:{width:w,height:h*frames.length,channels:3,pageHeight:h}}).gif({loop:0,delay:delays,keepDuplicateFrames:true,colours:2,dither:0}).toFile(name);
 const meta=await sharp(name).metadata()
 assert.equal(meta.pages,frames.length)
 assert.deepEqual(meta.delay,delays)
 console.log(name,meta.width,meta.height,meta.pages)
}
const selected=(i,v,k=-1)=>screenPixels(V(i),[-29,v,96,83,56],k)
fs.writeFileSync('PERF.png',image(selected(0,0),128,64,5))
const overview=new Set()
for(let i=0;i<4;i++){
 paste(overview,0,i*68,selected(i,30),128,128)
}
fs.writeFileSync('full.png',image(overview,128,268,4))

const signed=v=>v>0?'+'+v:String(v)
const sheet=new Set()
for(let [n,v] of [-63,-35,0,35,63].entries()){
 let x=20+n*26
 label(sheet,signed(v),x,4,144)
 for(let row=0;row<4;row++){
  let y=14+row*21
  paste(sheet,x-10,y,sprite(row+2,1,v),144,21)
 }
}
for(let row=0;row<4;row++)label(sheet,String(row+1),4,20+row*21,144)
fs.writeFileSync('comparison.png',image(sheet,144,99,6))
function allAt(v){
 let p=strip(v)
 label(p,'TAIL',52,32,128)
 label(p,signed(v),75,32,128)
 return p
}
async function run(){
 await gif('tail.gif',motion.map(allAt),128,41,7,delays)
 await gif('smoke.gif',motion.map(v=>selected(0,v,v===0?-1:1)),128,64,5,delays)
 const scenes=[],ms=[]
 for(let i=0;i<4;i++){
  for(let [j,v] of motion.entries()){
   scenes.push(selected(i,v,v===0?-1:1))
   ms.push(v===0?650:delays[j])
  }
 }
 await gif('PERF.gif',scenes,128,64,5,ms)
}
run().catch(e=>{console.error(e);process.exitCode=1})
const html=fs.readFileSync('template.html','utf8').replace('/*TYPE*/',()=>JSON.stringify(fonts)).replace('/*CODE*/',()=>code).replace('/*NAMES*/',()=>JSON.stringify(opts))
fs.writeFileSync('TAIL.html',html)

