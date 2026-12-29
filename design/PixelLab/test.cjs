const fs=require('fs'),assert=require('assert'),vm=require('vm');
let map={},canvasCount=0,count=0;
const ctx={fillRect(x,y,w,h){assert(x>=0&&y>=0&&x+w<=128&&y+h<=54);count++}};
function el(){return {appendChild(){},getContext(){canvasCount++;return ctx},querySelector(){return el()},setAttribute(k,v){this[k]=v}}}
const document={createElement:el,getElementById(id){return map[id]??=el()}};
const js=fs.readFileSync(__dirname+'/PixelLab.html','utf8').split('<script>')[1].split('</script>')[0];
vm.runInNewContext(js+`
if(cards.length!==10)throw Error();
for(const c of cards){
 c.range.max=c.d.old.length-1;
 if(c.d.new.length!==c.d.old.length)throw Error();
 for(let i=0;i<c.d.new.length;i++){
  c.range.value=i;c.range.oninput();$('stock').onclick();$('lock').onclick();$('draft').onclick();paint(c,true)
 }
}
$('play').onclick();move(3600);$('play').onclick();$('reset').onclick()
`,{document,performance:{now:()=>0},requestAnimationFrame:()=>1,cancelAnimationFrame(){},clearTimeout(){},setTimeout(){}});
console.log(canvasCount,'screens',count,'pixels checked')
