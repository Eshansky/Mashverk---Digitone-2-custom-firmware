const fs=require('fs'),pages=require('../pages.json'),src=fs.readFileSync('pets.js','utf8'),sprite=Function(src+';return sprite')()
const bank=[0,1,2,3].map(k=>Array.from({length:128},(_,v)=>sprite(k,v)))
function gif(file,W,H,scale,frames){
 const u=n=>[n&255,n>>8], w=W*scale,h=H*scale
 const blocks=[Buffer.from('GIF89a'),Buffer.from([...u(w),...u(h),240,0,0,13,16,18,247,251,249,33,255,11]),Buffer.from('NETSCAPE2.0'),Buffer.from([3,1,0,0,0])]
 for(const [delay,px] of frames){
 let data=[],acc=0,bits=0
 function emit(v){acc|=v<<bits;bits+=3;while(bits>=8){data.push(acc&255);bits-=8;acc>>=8}}
 for(let i=0;i<w*h;i++){if(!(i%2))emit(4);emit(+px.has(Math.floor(i/w/scale)*W+Math.floor(i%w/scale)))}
 emit(5);if(bits)data.push(acc)
 blocks.push(Buffer.from([33,249,4,4,...u(delay),0,0,44,0,0,0,0,...u(w),...u(h),0,2]))
 for(let i=0;i<data.length;i+=255)blocks.push(Buffer.from([Math.min(255,data.length-i),...data.slice(i,i+255)]))
 blocks.push(Buffer.from([0]))
 }
 fs.writeFileSync(file,Buffer.concat([...blocks,Buffer.from([59])]))
}
const grid=new Set()
for(let k=0;k<4;k++)for(let n=0;n<10;n++)bank[k][n===9?127:Math.round(n*126/8)].forEach(i=>grid.add((4+Math.floor(i/21)+23*k)*280+4+n*28+i%21))
gif('Stages.gif',280,94,5,[[100,grid]])
const order=[0,1,2,3],labels=['KICK','PERC','SNARE','METAL'],font=require('../../PixelLab/font.json')
function lineUp(v){
 let p=new Set()
 order.forEach((k,x)=>{
  const at=(a,b)=>p.add(b*132+x*33+a+16)
  bank[k][v].forEach(i=>at(i%21-10,4+Math.floor(i/21)))
  let t=labels[x]
  for(let j=0;j<t.length;j++)for(let [a,b] of font[t[j]])at(a+Math.round(5*(j-(t.length-1)/2)),29+b)
 })
 return p
}
gif('Band.gif',132,34,6,[0,16,32,48,64,80,96,112,126,127,126,112,96,80,64,48,32,16].map(v=>[v===0?60:v===127?48:v===126?32:22,lineUp(v)]))
gif('Max.gif',132,34,6,[[100,lineUp(127)]])
fs.writeFileSync('BODY.html',`<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>BODY · Digitone II</title>
<style>*{box-sizing:border-box}body{margin:0;background:#141617;color:#fafaf7;font:16px system-ui}main{width:min(94%,990px);margin:4vh auto}header,footer,figcaption{display:flex;align-items:center;justify-content:space-between;gap:12px}section{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}h1{font-size:36px;margin:0}output,small{font:bold 15px monospace;color:#b1e6cb}figure{margin:0}canvas{width:100%;image-rendering:pixelated;background:#080a0b}figcaption{margin-bottom:10px;font-weight:600}button,select{background:#282b2c;color:white;border:1px solid #525657;border-radius:6px;padding:8px;font:inherit;cursor:pointer}footer{margin:16px 0 24px;padding-top:16px;border-top:1px solid #383b3c;position:sticky;top:0;background:#141617;padding-bottom:10px}input{flex:1;min-width:40px;accent-color:#b1e6cb}output{min-width:80px;text-align:right}button{min-width:90px}@media(max-width:680px){section{grid-template-columns:1fr}}
</style><main><header><h1>BODY</h1><small>DIGITONE II / SYN 1</small></header><footer><button>Пуск</button><input type="range" min="0" max="127" value="127" aria-label="BODY"><output></output></footer><section>${labels.map((t,i)=>'<figure><figcaption>'+t+'<select aria-label="'+t+'">'+['Губы','Насос','Улитка','Колокол'].map((a,k)=>'<option '+(order[i]===k?'selected':'')+'>'+a+'</option>').join('')+'</select></figcaption><canvas width="128" height="54"></canvas></figure>').join('')}</section></main>
<script>const pages=${JSON.stringify(pages)};
${src}
const ctl=document.querySelector('input'),pick=document.querySelectorAll('select'),btn=document.querySelector('button'),out=document.querySelector('output');let run=false,dir=-1;
function draw(){const v=+ctl.value;out.textContent='BODY '+String(v).padStart(3,'0');btn.textContent=run?'Пауза':'Пуск';document.querySelectorAll('canvas').forEach((el,k)=>{let c=el.getContext('2d');c.clearRect(0,0,128,54);c.fillStyle='#f7fbf9';for(let i of pages[k])c.fillRect(i%128,Math.floor(i/128),1,1);for(let i of sprite(pick[k].selectedIndex,v))c.fillRect(101+i%21,29+Math.floor(i/21),1,1)})}
ctl.oninput=()=>{run=false;draw()};btn.onclick=()=>{run=!run;draw()};pick.forEach(el=>el.onchange=draw);draw();let hold=0;setInterval(()=>{if(run){if(hold>0){hold--;return}if(+ctl.value===127)dir=-1;if(+ctl.value===0)dir=1;ctl.value=Math.min(127,Math.max(0,+ctl.value+dir*2));if(+ctl.value===127)hold=12;draw()}},35)
</script></html>`)
