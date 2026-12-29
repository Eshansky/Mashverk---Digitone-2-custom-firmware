const fs=require('fs'),{PNG}=require('pngjs'),assert=require('assert').strict
const code=fs.readFileSync('pixels.js','utf8')
const fonts=JSON.parse(fs.readFileSync('type.json'))
const {screenPixels,sprite,tour,first,second,example}=Function('fonts',code+'\nreturn {screenPixels,sprite,tour,first,second,example}')(fonts)
const w=128,h=64
function draw(sets,width,scale,filename){
 const rows=Math.ceil(sets.length/width)
 const pad=sets.length>1?4:0
 const stride=w+pad,high=h+pad;
 const W=scale*(stride*width-pad),H=scale*(high*rows-pad)
 let png=new PNG({width:W,height:H})
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const i=x/scale|0,j=y/scale|0
  let z=sets[(i/stride|0)+(j/high|0)*width]
  const on=i%stride<w&&j%high<h
  const pix=!on?42:z.has(i%stride+j%high*w)?251:13
  const q=(y*W+x)*4
  png.data[q]=pix;png.data[q+1]=pix;png.data[q+2]=pix;png.data[q+3]=255
 }
 fs.writeFileSync(filename,PNG.sync.write(png))
}
const view=(p,v=example,k=-1,tab=0,mask=0xcb75)=>screenPixels(p,v,k,tab,mask)
draw([view(first),view(second),view(first,example,4),view(second,example,1)],2,5,'compare.png')
draw([view(second,example,-1,1)],1,5,'tracks.png')
draw([view(first,[0,0,0,0,0]),view(second,[0,0,0,0,0]),view(first,[-63,63,127,127,127]),view(second,[63,63,127,127,127])],2,5,'ends.png')
function rawFrames(name,variants){
 const frames=[]
 for(let a of tour()){
  const b=Buffer.alloc(1028)
  b.writeUInt32BE(a.ms)
  for(const p of view(variants,a.v,a.k,a.tab,a.mask)){
   let x=p%128,y=p>>7;
   b[4+x*8+((63-y)>>3)]|=1<<(y&7)
  }
  frames.push(b)
 }
 fs.writeFileSync(name+'.frames',Buffer.concat(frames))
}
for(let [n,v] of [['A',first],['B',second]])rawFrames(n,v)
function crop(s,x,y,w,h){return [...s].filter(v=>v%128>=x&&v%128<x+w&&(v>>7)>=y&&(v>>7)<y+h).sort((a,b)=>a-b)}
let n=0
for(let vv of [first,second]){
 let fixed=view(vv)
 for(let k=0;k<5;k++)for(let t=k<2?-63:0;t<=(k<2?63:127);t++){
  let vals=[...example];vals[k]=t
  let s=view(vv,vals,k);n++
  assert.deepEqual(crop(s,47,38,76,26),crop(fixed,47,38,76,26))
  assert.deepEqual(crop(s,0,10,19,54),crop(fixed,0,10,19,54))
  assert.equal(crop(s,125,27,3,14).length,10)
  assert.equal(crop(s,17,0,111,10).length>850,true)
 }
}
for(let i=0;i<16;i++){
 let on=view(first,example,-1,1,1<<i),off=view(first,example,-1,1,0)
 let change=[...new Set([...on,...off])].filter(p=>on.has(p)!==off.has(p))
 assert.equal(change.length,121)
 for(let p of change)assert.equal(((p%128-5)/15|0)+(p>>7>=37?8:0),i)
}
console.log(n,'values, two banks. 16 mask toggles. Samples per GIF:',tour().length)

