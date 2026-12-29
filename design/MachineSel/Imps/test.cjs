const fs=require('fs'),assert=require('node:assert'),vm=require('vm')
const script=fs.readFileSync('BYPASS.html','utf8').split('<script>')[1].split('</script>')[0]
let nodes={},down
class El {
 constructor(){this.tags={};this.kids=[];this.canvas=new Uint8Array(8192)}
 setAttribute(k,v){this[k]=v}
 appendChild(e){this.kids.push(e)}
 getContext(){
 const me=this
 return {fillRect(x,y,w,h){assert(x>=0&&y>=0&&x+w<=128&&y+h<=64);if(w>1)me.canvas.fill(0);else me.canvas[y*128+x]=1}}
 }
 click(){this.onclick()}
 querySelector(k){return this.tags[k]??=new El()}
}
let document={getElementById(id){return nodes[id]??=new El()},createElement(){return new El()}}
let window={addEventListener(k,l){down=l}}
vm.runInNewContext(script+`
assert(buttons.length===22)
function checkFrame(s){assert(s.length===2048);const frame=$('screen').canvas;for(let k=0;k<8192;k++)assert.equal(frame[k],(parseInt(s[k>>2],16)>>(3-(k&3)))&1)}
checkFrame(M.data[0][5])
$('yes').click()
for(let i=0;i<5;i++){
 $('yes').click();assert(active===i)
 for(const j of [0,1,2,3,4]){
  at=j;for(let v=0;v<=(j===0?6:2);v++){$(['now','a','b','c','d','e','f'][v]).click();checkFrame(M.states[i][j][v])}
 }
 at=i;$('down').click()
}
$('no').click();$('reset').click();checkFrame(M.data[0][5])
for(let [e,i,v] of buttons){e.click();assert(choice[i]===v);assert(choice[0]===choice[1]);if(i===1||i===2)$('yes').click();checkFrame(M.data[i][v])}
assert($('summary').textContent.includes("MIDI B"))
$('reset').click()
`,{window,document,assert,Uint8Array})
for(let key of ['Enter','ArrowDown','ArrowDown','ArrowDown','ArrowDown','Enter','Escape','ArrowRight'])down({key,preventDefault(){}})
console.log('Local interface: selection, reset, 95 FX states, 22 cards, keyboard and pixels PASS.')
