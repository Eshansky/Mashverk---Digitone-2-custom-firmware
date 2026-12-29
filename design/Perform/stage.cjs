const fs=require('fs'),{PNG}=require('pngjs')
const {sprite}=Function(fs.readFileSync('pixels.js','utf8')+'\nreturn {sprite}')();
let w=26*7,h=22*10+4,scale=5
let im=new PNG({width:w*scale,height:h*scale})
for(let i=0;i<im.data.length;i+=4){im.data[i]=13;im.data[i+1]=15;im.data[i+2]=17;im.data[i+3]=255}
for(let b=0;b<=1;b++)for(let k=0;k<5;k++){
 let count=0,s=new Set();
 for(let v=k<2?-63:0;v<=(k<2?63:127);v++){
  let a=sprite(b,k,v)
  s.add([...a].sort((a,b)=>a-b).join(','))
 }
 console.log(b,k,s.size)
 for(let j=0;j<7;j++){
 let v=Math.round((k<2?-63:0)+j/6*(k<2?126:127));
 for(let z of sprite(b,k,v)){
  let x=2+j*26+z%21,y=2+(b*5+k)*22+(z/21|0)+4*b
  for(let i=0;i<scale;i++)for(let l=0;l<scale;l++)im.data.fill(255,((y*scale+i)*w*scale+x*scale+l)*4,((y*scale+i)*w*scale+x*scale+l)*4+3)
 }
 }
}
fs.writeFileSync('stages.png',PNG.sync.write(im))
