// Convert the selected 21 x 17 PERF artwork into byte-indexed 7-column strips.
// Only the eight selected icons go into the ColdFire image. No runtime JS or floats.
const fs=require('fs'), path=require('path'), assert=require('node:assert/strict')
const root=path.resolve(__dirname,'../../design/Perform')
const read=p=>fs.readFileSync(path.join(root,p),'utf8')
const variants=[0,2,1,1,0,3,3,3]
const source=read('pixels.js').replace(' if(variant===0){',()=>fs.readFileSync(path.join(__dirname,'sprites89.js'),'utf8')+read('Incense/sprites.js')+'\n if(variant===0){')
const {sprite,screenPixels}=Function('fonts',source+'\nreturn {sprite,screenPixels}')(JSON.parse(read('type.json')))
function intern(dict,v) {
 if(!dict.has(v))dict.set(v,dict.size)
 return dict.get(v)
}
const frames=[], columns=[], tiles=[], offsets=[], names=[]
for(let k=0;k<8;k++){
 const masks=new Map, tileset=new Map
 offsets.push([columns.length,tiles.length/7])
 for(let q=0;q<128;q++){
  const v=k<2?Math.min(q,126)-63:q
  const pix=sprite(variants[k],k,v)
  const frame=Array(21).fill(0)
  for(const p of pix){
   assert(p>=0&&p<357)
   frame[p%21]|=1<<(p/21|0)
  }
  for(let i=0;i<21;i+=7){
   const strip=frame.slice(i,i+7).map(col=>intern(masks,col)).join(',')
   frames.push(intern(tileset,strip))
  }
 }
 assert(masks.size<=256&&tileset.size<=256)
 columns.push(...masks.keys())
 for(const row of tileset.keys())tiles.push(...row.split(',').map(Number))
}
function data(name,kind,values){
 let s='static const unsigned '+kind+' '+name+'[] = {\n'
 for(let i=0;i<values.length;i+=21)s+=' '+values.slice(i,i+21).join(',')+',\n'
 return s+'};\n'
}
if(require.main===module){
 process.stdout.write(data('perfMasks','int',columns)+data('perfOffsets','short',offsets.flat())+
                      data('perfTiles','char',tiles)+data('perfFrames','char',frames))
}
module.exports={sprite,variants,screenPixels}
