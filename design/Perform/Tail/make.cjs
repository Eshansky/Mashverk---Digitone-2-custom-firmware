const fs=require('fs'),{PNG}=require('pngjs'),assert=require('assert').strict
const code=fs.readFileSync('../pixels.js','utf8').replace(' if(variant===0){',()=>fs.readFileSync('tail.js','utf8')+'\n if(variant===0){')
const fonts=JSON.parse(fs.readFileSync('../type.json'))
const {screenPixels,sprite,example}=Function('fonts',code+'\nreturn {screenPixels,sprite,example}')(fonts)
const V=(i)=>[0,i+2,1,1,0];
const opts=['Комета','Рулетка','Такса','Пицца','Волна']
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
for(let i=0;i<5;i++){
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
fs.writeFileSync('steps.png',image(all,182,110,5))

const sharp=require('sharp');
function strip(v) {
 let s=new Set()
 for (let i=0;i<5;i++){
  const x=i*32;
  paste(s,x+6,3,sprite(i+2,1,v),160,21)
  label(s,String(i+1),x+16,23,160)
  if(i)for(let y=4;y<27;y+=2)s.add(160*y+x)
 }
 return s
}
const vals=[0,-4,-8,-12,-16,-20,-24,-28,-32,-36,-40,-44,-48,-52,-56,-60,-63];
const motion=[...vals,...vals.slice(0,-1).reverse(),...vals.slice(1).map(x=>-x),...vals.slice(1,-1).reverse().map(x=>-x)]
const delays=motion.map(v=>v===0?600:Math.abs(v)===63?660:70)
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
fs.writeFileSync('PERF.png',image(selected(0,30),128,64,5))
const overview=new Set()
for(let i=0;i<5;i++){
 paste(overview,0,i*68,selected(i,30),128,128)
}
fs.writeFileSync('full.png',image(overview,128,336,4))
const demo=[selected(0,30),...motion.map(v=>selected(0,v,1)),selected(0,0)]
async function main(){
 await gif('TAIL.gif',motion.map(strip),160,31,6,delays)
 await gif('PERF.gif',demo,128,64,5,[1000,...delays,1000])
}
main().catch(e=>{console.error(e);process.exitCode=1})
const html=fs.readFileSync('template.html','utf8').replace('/*TYPE*/',()=>JSON.stringify(fonts)).replace('/*CODE*/',()=>code).replace('/*NAMES*/',()=>JSON.stringify(opts))
fs.writeFileSync('TAIL.html',html)


// TAIL B on the selected panel. End points are symmetrical in both directions.
const signed=v=>v>0?'+'+v:String(v)
const ruler=new Set(),height=32,width=5*32;
for(let [i,v] of [-63,-32,0,32,63].entries()){
 paste(ruler,i*32+6,3,sprite(3,1,v),width,21)
 label(ruler,signed(v),i*32+16,23,width)
}
for(let v=1;v<=63;v++){
 const m=sprite(3,1,-v),p=sprite(3,1,v)
 const c=10-Math.floor((1+Math.round(9*(v-1)/62))/2)
 for(let y of [7,9])assert(p.delete(21*y+c))
 assert.deepEqual(new Set([...m].map(x=>(x/21|0)*21+20-x%21)),p)
}
fs.writeFileSync('bipolar.png',image(ruler,width,height,6))
const movie=[selected(1,0),...motion.map(v=>selected(1,v,1)),selected(1,0)]
gif('bipolar.gif',movie,128,64,5,[620,...delays,540]).catch(err=>{console.error(err);process.exitCode=1})

