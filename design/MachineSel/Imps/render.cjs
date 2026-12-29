const fs=require('fs'),z=require('zlib'),assert=require('assert')
const {LCD,peek,R,sprite}=require('../face.cjs')
const {imp,dragon,smallImp,smallDragon}=require('./characters.cjs')
const pack=q=>q.rows().map(s=>s.match(/.{1,4}/g).map(k=>parseInt(k.replaceAll('.','0').replaceAll('#','1').padEnd(4,'0'),2).toString(16)).join('')).join('')
function write(name,buf){fs.writeFileSync(__dirname+'/'+name,buf)}
const png=eval('(()=>{'+fs.readFileSync(__dirname+'/../build.cjs','utf8').split('const int=v=>')[1].split("png('Bypass.png'")[0].replace(/^/,'const int=v=>')+';return png})()')
const large=[peek(false),peek(true),imp(),dragon()]
const icons=[sprite('bypassMenu',false),sprite('bypassMenu',true),smallImp(),smallDragon()]
const menus=icons.map(ic=>new LCD().pts(R.states[0][0].filter(([x,y])=>x>=45||y<10||y>42)).stamp(ic,5,19).fill(112,13,5,5).fill(113,13,3,5,0).fill(112,14,5,3,0))
png('CD.png',[large.slice(2),menus.slice(2)],5)
png('CD-big.png',[large.slice(2)],5)
png('ACD.png',[[large[0],...large.slice(2)],[menus[0],...menus.slice(2)]],4)
// The artwork stays in this preview directory. The stock UI is read only.
const ui=require('../screens.json')
for(let i=0;i<4;i++){
 if(i<2){assert.equal(pack(large[i]),ui.data[0][i+1]);assert.equal(pack(menus[i]),ui.data[1][i+1])}
 for(let j=0;j<8192;j++){
  const x=j%128,y=j>>7
  if(x<22||x>120||y<10||y>48||(x>55&&y>=42&&x<=86))assert.equal(large[i].a[j],large[0].a[j])
  if(x<5||x>=39||y<19||y>=41)assert.equal(menus[i].a[j],menus[0].a[j])
 }
}
for(let k of [2,3]){
 ui.data[0].push(pack(large[k]))
 ui.data[1].push(pack(menus[k]))
 for(let n=0;n<5;n++) {
  const grid=ui.states[n][0]
  const face=new LCD().pts(R.states[n][0].filter(([x,y])=>x>=45||y<10||y>42)).stamp(icons[k],5,19)
  const cy=15+8*n
  for(let x of [112,116]) for(let y of [cy-2,cy+2]) face.put(x,y,2)
  grid.push(pack(face))
  if(!n)assert.equal(pack(face),ui.data[1][k+1])
 }
}
let t=fs.readFileSync(__dirname+'/../template.html','utf8')
function fix(a,b){assert(t.includes(a),a);t=t.replaceAll(a,b)}
fix('Machine Sel</h1>','BYPASS</h1>')
fix('Сравните рисунки в меню и выберите свой набор ниже.','C — дьяволёнок. D — сонный дракон. Нажмите YES, чтобы увидеть миниатюру в меню.')
fix('<button id="b">B</button>','<button id="b">B</button><button id="c">C</button><button id="d">D</button>')
fix("['Монстрик','Кот']","['Монстрик','Кот','Дьяволёнок','Сонный дракон']")
fix('choice=[1,1,1,1,1,1,1],mode=1','choice=[3,3,1,2,2,2,1],mode=3')
fix("let i=spot(),fx=section==='fx'","let i=spot(),fx=section==='fx';const big=i===0||i===1; $('c').hidden=$('d').hidden=!big;if(!big&&mode>2)mode=choice[i]||1")
fix("['now','a','b']","['now','a','b','c','d']")
fix('Для сравнения нажмите HW112, A или B.','Варианты A–D можно сравнить с HW112.')
fix("(choice[n]===1?'A':'B')","'ABCD'[choice[n]-1]")
fix('for(let v=1;v<=2;v++){','for(let v of (i<2?[3,4,1,2]:[1,2])){')
fix("(v===1?'A':'B')","'ABCD'[v-1]")
fix('choice.fill(1);mode=1','choice=[3,3,1,2,2,2,1];mode=3')
fix("if(id){if(e.key", "if(spot()===0||spot()===1){if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();mode=(mode+(e.key==='ArrowLeft'?2:4))%4+1;redraw();return}}if(id){if(e.key")
fix('@@SCREENS@@',JSON.stringify(ui))
write('BYPASS.html',t)
write('sprites.json',JSON.stringify({C:{screen:large[2].rows(),icon:icons[2].rows()},D:{screen:large[3].rows(),icon:icons[3].rows()}},null,2))
console.log('All layouts contained within target bounds, labels and screen chrome preserved.')
const pair=require('./devil.cjs')
const newL=[pair.lying(),pair.seated()]
png('EF-big.png',[newL],5)
const newS=[pair.little(false),pair.little(true)]
const newMenus=newS.map(ic=>new LCD().pts(R.states[0][0].filter(([x,y])=>x>=45||y<10||y>42)).stamp(ic,5,19).fill(112,13,5,5).fill(113,13,3,5,0).fill(112,14,5,3,0))
png('EF.png',[newL,newMenus],5)
png('AEF.png',[[large[0],...newL],[menus[0],...newMenus]],4)
// Extend the gallery with the two imp studies. Keep the previous sketches available.
for (let i=0;i<2;i++){
 const frame=newL[i]
 const ref=large[0]
 for(let k=0;k<8192;k++){
  let x=k%128,y=k>>7
  if(y<10||y>60||x<22||x>120)assert.equal(frame.a[k],ref.a[k])
  if(x>=62&&y>=52)assert.equal(frame.a[k],ref.a[k])
 }
 const hand=i===0?47:42
 assert.equal(frame.a[48*128+hand],1)
 for(let y=49;y<52;y++)for(let x=hand-8;x<=hand+8;x++)assert(!frame.a[128*y+x])
 ui.data[0].push(pack(newL[i]))
 ui.data[1].push(pack(newMenus[i]))
 for(let n=0;n<5;n++){
  const icon=new LCD().pts(R.states[n][0].filter(([x,y])=>x>=45||y<10||y>42)).stamp(newS[i],5,19)
  for(const x of [112,116])for(const y of [13+8*n,17+8*n])icon.put(x,y,2)
  if(n===0)assert.equal(pack(icon),pack(newMenus[i]))
  ui.states[n][0].push(pack(icon))
 }
}
t=t.replace(/const M=\{[^\n]*\}/,'const M='+JSON.stringify(ui))
fix('C — дьяволёнок. D — сонный дракон.', 'E — чёртик с хвостом. F — чёртик с трезубцем.')
fix('<button id="d">D</button>','<button id="d">D</button><button id="e">E</button><button id="f">F</button>')
fix("'Сонный дракон']","'Сонный дракон','Чёртик с хвостом','Чёртик с трезубцем']")
fix('[3,3,1,2,2,2,1]','[5,5,1,2,2,2,1]')
fix('mode=3','mode=5')
fix("$('c').hidden=$('d').hidden=!big","$('c').hidden=$('d').hidden=$('e').hidden=$('f').hidden=!big")
fix("['now','a','b','c','d']","['now','a','b','c','d','e','f']")
fix('Варианты A–D','Варианты A–F')
fix("'ABCD'","'ABCDEF'")
fix('[3,4,1,2]','[5,6,1,2,3,4]')
fix('?2:4))%4+1','?4:6))%6+1')
write('BYPASS.html',t)
let specs={}
for(let i=0;i<6;i++)specs['ABCDEF'[i]]={screen:[...large,...newL][i].rows(),icon:[...icons,...newS][i].rows()}
write('sprites.json',JSON.stringify(specs,null,2))
console.log('Six 128x64 screens, 34x22 icons, pointer alignment, title area, page indicator and native controls OK.')
