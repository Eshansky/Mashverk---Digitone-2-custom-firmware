// Bipolar TAIL explorations. Value alone selects the picture, with a unique
// zero pose. Coordinates are local to the same 21 x 17 SYN cell as before.
 if(k===1 && variant>=2){
  const pos=Math.ceil(Math.max(0,v)/7),neg=Math.ceil(Math.max(0,-v)/7)
  function spark(x,y){line(x-1,y,x+1,y);line(x,y-1,x,y+1)}
  function chips(x,y){line(x,y,x+2,y);dot(x+1,y-1)}
  if(variant===2){
   // A young plant. Each leaf bends, falls, and finally the pot breaks.
   if(neg<7){
    line(6,12,14,12,14,13,13,13,12,16,8,16,7,13,6,13,6,12)
    if(neg>4)line(10,12,9,13,10,14,9,15)
   }else{
    const j=neg-7
    line(5-j,13+j,7-j,13+j,8,16,6-j,16)
    line(11,16,14+j,16,15+j,13+j,13+j,13+j)
    chips(9,16)
    if(j)dot(4,13-j)
    dot(17,11+j)
   }
   if(!neg){
    // The stalk always meets both leaves and the bottom of the bud.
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
   }else{
    if(neg<6)line(10,11,10,10,12,8+round(neg/2))
    if(neg===1){line(9,10,6,7,3,8,6,10,9,10);line(10,10,14,6,17,7,15,9,12,9)}
    if(neg===2){line(9,10,6,8,3,10,6,10,8,9);line(11,9,14,7,17,9,13,9)}
    if(neg===3){line(8,10,5,10,3,12,6,11);line(12,9,15,8,17,10,14,10)}
    if(neg===4){line(5,12,3,13,3,14);line(12,10,15,10,17,12,14,11)}
    if(neg===5){line(2,15,4,14);line(14,11,17,13,17,12)}
    if(neg>=6&&neg<9){line(1,16,4,15);line(16,14+neg-6,19,15)}
    if(neg<5)dot(7,6+neg)
    if(neg===9){dot(1,16);line(18,16,19,16);dot(10,12)}
   }
  }
  if(variant===3){
   // A cottage with a peaked roof. Towers and a pennant grow from the sides.
   if(!neg){
    let top=4-Math.min(2,Math.floor(pos/4))
    const house=Math.min(5,4+Math.floor(pos/2))
    const roof=top+house
    side(L=>L(0,top,house,roof,house+1,roof,house,roof,house,15,0,15))
    line(9,15,9,11,11,11,11,15)
    dot(10,top+3);dot(10,top+4)
    if(pos>=1&&pos<4)line(13,top+3,13,top+1)
    if(pos>=2){for(let x of [7,13])line(x,9,x,10)}
    if(pos>=3)for(let s of [-1,1]){
     const x=10+s*9,y=14-Math.min(8,(pos-2)*2)
     line(x,y,x,15,10+s*5,15)
     line(x,y,10+s*5,y)
     if(pos>=4)line(10+7*s,y+2,10+7*s,y+3)
     if(pos>=6){
      for(let j=5;j<=9;j+=2)dot(10+s*j,y-1)
     }
     if(pos===7)line(x,4,x,3)
     if(pos>=8&&s===-1){
      line(x+1,4,x+1,0,x+4,0,x+3,1,x+1,1)
     }
     if(pos===9&&s===1)line(x-1,4,x-1,0,x-4,0,x-3,1,x-1,1)
    }
   }else if(neg<=4){
    const drop=[0,0,1,2,4][neg]
    line(5,8,9,4,10,4,9,7)
    line(11,5+drop,15,9+drop,14,9+drop,14,15,6,15,6,8)
    line(9,15,9,11+Math.min(3,drop),11,11+Math.min(3,drop),11,15)
    line(9,7,10,8,9,9)
    if(neg>=2){dot(16+neg,7+drop);dot(4,7)}
    if(neg>=3){line(5,8,3,10);dot(1,10+drop);dot(12,6)}
    if(neg===4){block(6,9,1,2,0);line(8,11,7,12)}
   }else{
    const t=neg-5
    line(4-t,15,16+t,15)
    if(t<3){line(6,15,6,10+t*2,9,9+t*2);line(14,15,14,12+t,11,10+t*2)}
    if(t<2){line(3,9+t,6,6+t);line(11,6+t*3,14,8+t*3);dot(9,4+t*2)}
    if(t>0){chips(2,15);chips(7,14);chips(13,15);chips(16,14)}
    line(10,14,11,13,12,14)
    dot(18,9+t);dot(5,8+t)
    if(t>1){line(11-t,9+t,12-t,9+t);dot(13,6+t);dot(2,10+t)}
   }
  }

  if(variant===4){
   // Heart, clean centre. Lightning split followed by two disintegrating lobes.
   if(!neg){
    const w=5+Math.ceil(pos/3),t=4-Math.min(2,Math.floor(pos/2)),b=13+Math.min(3,Math.floor(pos/2));
    side(L=>L(0,t+2,2,t,w-2,t,w,t+2,w,b-w,0,b))
    if(pos>0){
     line(10-w+2,t+3,10-w+3,t+2)
     if(pos>=3)dot(10-w+4,t+2)
    }
    if(pos>=4){
     side(L=>L(0,b-3,w-3,b-w))
    }
    if(pos>=5){dot(2,2);dot(18,2)}
    if(pos>=6){dot(2,12);dot(18,12)}
    if(pos>=7){spark(1,1);spark(19,1)}
    if(pos>=8){spark(2,13);spark(18,13)}
    if(pos===9){dot(0,8);dot(20,8);line(10,0,10,1)}
   }else if(neg<4){
    side(L=>L(0,6,2,4,3,4,5,6,5,8,0,13))
    line(10,6,9,8,11,8)
    if(neg>=2)line(11,8,9,10,10,10)
    if(neg>=3)line(10,10,11,11,10,13)
   }else if(neg<7){
    const d=neg-3,j=(d-1)*(d-1)
    for(let s of [-1,1]){
     const x=10+d*s
     line(x,6+j,x+2*s,4+j,x+3*s,4+j,x+5*s,6+j,x+5*s,8+j,x+s,12+j)
     line(x,6+j,x-1,8+j,x+1,8+j,x-1,10+j,x+1,10+j,x,12+j)
    }
    if(neg>4){dot(10,4+j);dot(9,13);dot(11,15)}
   }else{
    const j=neg-7
    side(L=>{
     if(!j){L(3,11,5,9,7,9,9,11,9,13,7,15);L(3,12,4,14,5,15)}
     if(j===1){L(5,13,7,12,8,14);L(1,14,3,15)}
     L(4,16,6,16);L(8,15,9,15)
    })
    if(j===2){line(5,11,6,11,6,12);line(14,13,15,12);dot(8,14);dot(10,5)}
    for(let [x,y] of [[6,5],[9,9],[13,7],[2,8],[16,5],[10,12]])dot(x,y+j*2)
   }
  }
  if(variant===5){
   // Snowman. Hat and carrot survive the thaw.
   const snow=pos>4
   const hat=(x,y)=>{block(x-2,y,5,2);line(x-3,y+2,x+3,y+2)}
   if(!neg){
    const big=pos>=4, y=big?0:1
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
   }else{
    let fall=Math.min(8,neg),x=10-Math.floor(fall/3)
    if(neg<6){
     const y=6+fall
     ring(x,y,3);dot(x-1,y);dot(x+1,y);line(x+2,y+1,x+4,y+1)
     side(L=>L(1,8+fall,4,10+fall,4,14,3,15,0,15))
     if(neg<4)dot(10,11+fall)
     if(neg<3)dot(10,13+fall)
     side(L=>L(4,11+Math.min(3,fall),6,10+Math.min(5,2*fall)))
    }
    if(neg>=4){
     const w=4+neg-4
     line(10-w,15,12-w,14,8+w,14,10+w,15,8+w,16,12-w,16,10-w,15)
     if(neg>=6){dot(13,12);line(15,13,17,12);dot(3,12)}
    }
    hat(x,Math.min(10,fall+Math.max(0,neg-4)))
   }
  }
  return px
 }

