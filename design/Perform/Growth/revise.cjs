let fs=require('fs')
let s=fs.readFileSync('sprites.js','utf8')
function swap(left,right,val){let a=s.indexOf(left),b=s.indexOf(right,a);if(a<0||b<0)throw Error(left);s=s.slice(0,a)+val+s.slice(b)}
swap('    const t=round(Math.min','   }else{\n    if(neg<6)',`    // The stalk always meets both leaves and the bottom of the bud.
    if(pos<3){
     stamp(3,5,['.........XXXX..','XXXX....X...X..','X...X..X...X...','.X...XXX.XX....','..XXX..XX......','......XX.......','.......X.......'])
     if(pos===1)line(10,8,10,5);
     if(pos===2){line(10,8,10,5);block(9,3,3,2)}
    }else{
     line(10,6,10,12)
     stamp(2,7,['XXX.........XXX','X..XX.....XX..X','.X...X...X...X.','..XXX.XXX.XXX..','.......X.......'])
     if(pos===3)stamp(8,3,['X.X.X','X...X','.XXX.'])
     if(pos===4)stamp(8,2,['X.X.X','XX.XX','X...X','.XXX.'])
     if(pos===5)stamp(7,1,['X..X..X','X.X.X.X','XX...XX','X.....X','.X...X.','..XXX..'])
     if(pos>=6){
      stamp(6,0,['X...X...X','XX.X.X.XX','X.X...X.X','X.......X','X.......X','.X.....X.','..XX.XX..'])
      if(pos===7)line(8,3,8,4)
      if(pos>=8){line(8,3,8,4);line(12,3,12,4);dot(2,3);dot(18,3)}
      if(pos===9){spark(2,3);spark(18,3);dot(16,0);dot(4,0)}
     }
    }
`)
s=s.replace("if(pos>=1){line(13,5,13,3,14,3,14,6)}","if(pos>=1&&pos<4)line(13,top+3,13,top+1)")
s=s.replace('if(pos===7)dot(x,3)','if(pos===7)line(x,4,x,3)')
s=s.replace('if(pos===9&&s===1) {line(17,5,17,3);spark(17,1)}','if(pos===9&&s===1)line(x-1,4,x-1,0,x-4,0,x-3,1,x-1,1)')
s=s.replace('const w=5+Math.ceil(pos/3),t=4-Math.ceil(pos/3),b=13+Math.floor(pos/3);','const w=5+Math.ceil(pos/3),t=4-Math.min(2,Math.floor(pos/2)),b=13+Math.min(3,Math.floor(pos/2));')
s=s.replace('if(pos>=7){spark(3,1);spark(17,1)}','if(pos>=7){spark(1,1);spark(19,1)}')
s=s.replace('if(pos>=4){\n     side(L=>L(0,b-3,w-2,b-w-1))','if(pos>=4){\n     side(L=>L(0,b-3,w-3,b-w))')
s=s.replace('if(pos===9){dot(0,8);dot(20,8);dot(10,0)}','if(pos===9){dot(0,8);dot(20,8);line(10,0,10,1)}')
s=s.replace('if(neg>4){dot(10,4+j);dot(9,13);dot(11,15)}','if(neg>4){dot(10,4+j);dot(9,13);dot(11,15)}')
s=s.replace('for(let [x,y] of [[6,5]','if(j===2){line(5,11,6,11,6,12);line(14,13,15,12);dot(8,14);dot(10,5)}\n    for(let [x,y] of [[6,5]')
swap('    const w=3+Math.ceil(pos/4)','   }else{\n    let fall=',`    const big=pos>=4, y=big?0:1
    stamp(6,y,[
     '...XXX...','...XXX...','..XXXXX..',
     '.X.....X.','.X.X.X.X.','.X....XXX','..X...X..','..XXXXX..'
    ]);
    const w=(pos>=7?5:big?4:3)
    side(L=>L(2,y+7,w,y+9,w,13,w-2,15,0,15))
    dot(10,10+y);dot(10,12+y)
    let reach=6+Math.min(3,Math.ceil(pos/3)), raise=round(pos*.55)
    side(L=>L(w,11,reach,10-raise))
    if(pos>=2)side(L=>L(reach-1,11-raise,reach+1,11-raise))
    if(pos>=3)line(12,8,14,8,15,9)
    if(snow){dot(3,3);dot(17,1);dot(2,12)}
    if(pos>=6){dot(1,8);dot(18,11);dot(5,6)}
    if(pos>=7){line(3,16,17,16)}
    if(pos>=8){spark(3,2);spark(17,2)}
    if(pos>=9){spark(19,11);spark(1,12)}
`)
s=s.replace('ring(x,y,2);dot(x,y);line(x+2,y+1,x+3,y+1)','ring(x,y,3);dot(x-1,y);dot(x+1,y);line(x+2,y+1,x+4,y+1)')
s=s.replace('hat(x,Math.min(11,1+fall+Math.max(0,neg-4)))','hat(x,Math.min(10,fall+Math.max(0,neg-4)))')
fs.writeFileSync('sprites.js',s)
