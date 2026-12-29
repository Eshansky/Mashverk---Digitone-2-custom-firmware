const fs=require('fs'),vm=require('vm'),{strict:assert}=require('assert')
const html=fs.readFileSync('panel.html','utf8').replace('/*TYPE*/',()=>fs.readFileSync('type.json','utf8')).replace('/*PIXELS*/',()=>fs.readFileSync('pixels.js','utf8'))
fs.writeFileSync('PERFORM.html',html)
const els={},t=new Map;let id=0
function tag(){return {getContext(){return {fillRect(){}}},append(x){if(x.id)els[x.id]=x},setAttribute(k,v){this[k]=v},set innerHTML(x){reg(x)},getBoundingClientRect(){return {left:0,top:0,width:128,height:64}},setPointerCapture(){}}}
function reg(x){for(const m of x.matchAll(/id="(\w+)"/g))els[m[1]]=tag()}
reg(html.split('<script>')[0])
const state=vm.createContext({document:{getElementById:x=>els[x],createElement:()=>tag()},setTimeout:a=>{t.set(++id,a);return id},clearTimeout:i=>t.delete(i)})
const exec=s=>vm.runInContext(s,state)
exec(html.split('<script>')[1].split('</script>')[0])
function next(){const [i,f]=t.entries().next().value;t.delete(i);f()}
assert.equal(exec('variant.join("")'),'00000')
els.b.onclick();els.x0.onclick();assert.equal(exec('variant.join("")'),'01111')
for(let i=0;i<5;i++){
 els['s'+i].oninput({target:{value:'27'}})
 assert.equal(exec('k'),i);next();assert.equal(exec('k'),-1)
}
els.oled.onpointerdown({clientX:33,clientY:20});els.oled.onpointermove({clientY:0})
assert.equal(exec('values[0]'),39);els.oled.onlostpointercapture()
els.reset.onclick();assert.equal(exec('values.join("")'),'00000')
els.page.onclick();assert.equal(exec('tab'),1);els.t15.onclick();assert.equal(exec('mask'),32767)
els.page.onclick();els.play.onclick();let n=0;while(t.size&&n++<200)next()
assert.equal(exec('run'),false);assert.equal(exec('mask'),32767)
assert.equal(n,151)
console.log('Interactive controls, values, overlays, track mask and demo OK')

