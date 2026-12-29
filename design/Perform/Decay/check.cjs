const fs=require('fs'),vm=require('vm'),{strict:assert}=require('assert')
const html=fs.readFileSync('TAIL.html','utf8')
const els={},t=new Map;let id=0
function tag(){return {getContext(){return {fillRect(){}}},append(x){if(x.id)els[x.id]=x},setAttribute(k,v){this[k]=v},set innerHTML(x){reg(x)},getBoundingClientRect(){return {left:0,top:0,width:128,height:64}},setPointerCapture(){}}}
function reg(x){for(const m of x.matchAll(/id="(\w+)"/g))els[m[1]]=tag()}
reg(html.split('<script>')[0])
const state=vm.createContext({document:{getElementById:x=>els[x],createElement:()=>tag()},setTimeout:a=>{t.set(++id,a);return id},clearTimeout:i=>t.delete(i),setInterval:a=>{t.set(++id,a);return id},clearInterval:i=>t.delete(i)})
const exec=s=>vm.runInContext(s,state)
exec(html.split('<script>')[1].split('</script>')[0])
function next(){const [i,f]=t.entries().next().value;t.delete(i);f()}
assert.equal(exec('choice'),0);assert.equal(exec('values[1]'),0)
for (let j=0;j<4;j++) {
 els['b'+j].onclick()
 for(let n of [-63,-32,0,32,63]){
  els.pos.oninput({target:{value:n}})
  assert.equal(exec('active'),1);assert.equal(exec('values[1]'),n)
  next();assert.equal(exec('active'),-1)
 }
}
els.play.onclick();const frame=[...t.values()][0]
const seen=new Set();for(let i=0;i<104;i++){frame();seen.add(exec('values[1]'))}assert(seen.has(-63)&&seen.has(0)&&seen.has(63))
els.play.onclick();els.reset.onclick();assert.equal(exec('values[1]'),0)
console.log('TAIL controls, popup and timer OK')