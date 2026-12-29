const fs=require('fs'),pages=require('./pages.json'),src=fs.readFileSync('pets.js','utf8'),sprite=Function(src+';return sprite')()
const bank=[0,1].map(k=>Array.from({length:128},(_,v)=>sprite(k,v)))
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
function scene(v){
 let p=new Set()
 for(let k=0;k<2;k++){
  const add=(x,y)=>p.add((y+3)*268+4+k*132+x)
  pages[0].forEach(i=>add(i%128,Math.floor(i/128)))
  bank[k][v].forEach(i=>add(101+i%21,29+Math.floor(i/21)))
 }
 return p
}
gif('Kick.gif',268,60,4,[0,1,2,3,4,5,6,7,8,7,6,5,4,3,2,1].map(n=>[n===0||n===8?75:17,scene(Math.round(n*127/8))]))
let p=new Set()
for(let k=0;k<2;k++)for(let n=0;n<5;n++)bank[k][Math.round(n*127/4)].forEach(i=>p.add((4+Math.floor(i/21)+23*k)*140+4+n*28+i%21))
gif('Pets.gif',140,48,6,[[100,p]])
let all=new Set()
for(let k=0;k<2;k++)for(let n=0;n<9;n++)bank[k][Math.round(n*127/8)].forEach(i=>all.add((4+Math.floor(i/21)+23*k)*252+4+n*28+i%21))
gif('Stages.gif',252,48,5,[[100,all]])
fs.writeFileSync('BODY.html',`<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Digitone II · BODY</title>
<style>*{box-sizing:border-box}body{margin:0;background:#141617;color:#fafaf7;font:16px system-ui}main{width:min(94%,1080px);margin:7vh auto}header,section,footer{display:flex;align-items:center;justify-content:space-between;gap:18px}h1{font-size:clamp(28px,5vw,56px);letter-spacing:-.05em;margin:12px 0 24px}small,output{font:bold 15px monospace;color:#b1e6cb;letter-spacing:.08em}figure{margin:0;width:50%}canvas{width:100%;image-rendering:pixelated;background:#080a0b}figcaption{margin:16px 0;font-weight:600}button,select{background:#282b2c;color:white;border:1px solid #525657;border-radius:6px;padding:10px;font:inherit;cursor:pointer}footer{margin-top:22px;border-top:1px solid #383b3c;padding-top:22px}input{flex:1;min-width:40px;accent-color:#b1e6cb}output{min-width:80px;text-align:right}button{min-width:90px}@media(max-width:670px){section{flex-direction:column;gap:0}figure{width:100%}main{margin:3vh auto}footer{margin-top:12px}}
</style><main><header><small>DIGITONE II / SYN 1</small><select aria-label="Машина"><option>KICK</option><option>PERC</option><option>SNARE</option><option>METAL</option></select></header><h1>BODY</h1><section><figure><canvas width="128" height="54"></canvas><figcaption>01　Заяц</figcaption></figure><figure><canvas width="128" height="54"></canvas><figcaption>02　Лягушонок</figcaption></figure></section><footer><button>Пауза</button><input type="range" min="0" max="127" value="64" aria-label="BODY"><output></output></footer></main>
<script>const pages=${JSON.stringify(pages)};
${src}
const ctl=document.querySelector('input'),machine=document.querySelector('select'),btn=document.querySelector('button'),out=document.querySelector('output');let run=!matchMedia('(prefers-reduced-motion: reduce)').matches,dir=1;
function draw(){const v=+ctl.value;out.textContent='BODY '+String(v).padStart(3,'0');btn.textContent=run?'Пауза':'Пуск';document.querySelectorAll('canvas').forEach((el,k)=>{let c=el.getContext('2d');c.clearRect(0,0,128,54);c.fillStyle='#f7fbf9';for(let i of pages[machine.selectedIndex])c.fillRect(i%128,Math.floor(i/128),1,1);for(let i of sprite(k,v))c.fillRect(101+i%21,29+Math.floor(i/21),1,1)})}
ctl.oninput=()=>{run=false;draw()};btn.onclick=()=>{run=!run;draw()};machine.onchange=draw;draw();setInterval(()=>{if(run){if(+ctl.value===127)dir=-1;if(+ctl.value===0)dir=1;ctl.value=+ctl.value+dir*2;draw()}},35)
</script></html>`)
