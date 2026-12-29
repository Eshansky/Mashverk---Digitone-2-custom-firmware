const states=[]
for(let i=0;i<5;i++){
 let col=[]
 for(let j=0;j<5;j++){
  const origin=new LCD().pts(R.states[i][j])
  let active=15+8*i
  for(let r=0;r<5;r++)for(let x=112;x<117;x++)for(let v=-2;v<=2;v++){
    let w=origin.a[128*(15+8*r+v)+x]^(r===j)
    assert.equal(w,Number(i===r||v===0&&x===114),[i,j,r,x,v])
  }
  let elem=[]
  for(const k of [0,1,2]){
   let o=new LCD().pts(R.states[i][j])
   if(k){
    const p=(j===0||j===4)
    if(p)o.fill(0,10,45,33,0).stamp(sprite(j===0?'bypassMenu':'reverse',k===2),5,19)
    // Generate a rounded 5 px indicator independently of cursor position.
    o.fill(112,active-2,5,5,Number(i===j))
    o.fill(113,active-2,3,5,Number(i!==j)).fill(112,active-1,5,3,Number(i!==j))
    for(let y=0;y<64;y++)for(let x=0;x<128;x++){
      if(x<45&&y>=10&&y<=42&&p)continue
      let d=(x===112||x===116)&&Math.abs(y-active)===2
      assert.equal(o.a[y*128+x]^origin.a[y*128+x],Number(d))
    }
    if(i===j&&p)assert.equal(pack(o),manifest.data[j===0?1:2][k])
   }
   elem.push(pack(o))
  }
  col.push(elem)
 }
 states.push(col)
}
manifest.states=states
console.log('5 active effects × 5 cursor positions × 2 variants. Round indicator, correct inverse and non-icon pixels OK.')
for(let s=0;s<data.length;s++)for(let k=1;k<=2;k++){
 const q=data[s][k],was=data[s][0]
 const boxes=[[[20,10,119,62]],[[0,10,44,42],[112,13,116,17]],[[0,10,44,42],[112,45,116,49]],[[8,16,41,37]],[[8,16,41,37]],[[8,16,41,37]],[[8,16,41,37],[10,43,37,52]]][s]
 for(let y=0;y<64;y++) for(let x=0;x<128;x++)if(q.a[y*128+x]!==was.a[y*128+x])assert(boxes.some(([l,t,r,b])=>x>=l&&x<=r&&y>=t&&y<=b),[s,k,x,y])
}
console.log('14 screens. All visual changes contained in designated bounds.')
