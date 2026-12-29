// Parameter B. Positions show relative length, not a duration read from
// any one of the selected tracks. Start, peak and neutral tick are fixed.
 if(k===1 && variant>=2){
  const at=round(8*v/63), zero=11, end=zero+at
  const stop=(x,y)=>block(x-1,y-1,3,3)
  function curve(length,marker=true){
   // Parameterise both axes to preserve the near-vertical beginning of
   // the fall. The last part converges to the terminal sample.
   let x=0,y=0;
   for(let j=1;j<=48;j++){
    const t=j/48;
    const a=round(length*t), b=round(12*(1-(1-t)**2.1))
    if(x!==a||y!==b)line(x,y,a,b);
    x=a;y=b
   }
   if(marker)stop(length,12)
  }
  function neutral(){
   dot(zero,15);line(zero-1,16,zero+1,16)
  }
  if(variant===2){
   curve(end)
   neutral()
  }
  if(variant===3){
   // Reference decay remains in position even when the control passes zero.
   let ref=[]
   curve(zero,false);ref=[...px];px.clear()
   if(v)for(let j=1;j<ref.length;j+=3)px.add(ref[j])
   curve(end,false)
   line(end,10,end,13)
   neutral()
  }
  if(variant===4){
   // A miniature amplitude display. Heights and spacing of transients stay put.
   for(let x=0;x<=20;x++){
    let p=clamp(x/end,0,1)
    let h=round((1-p)**1.35*[7,3,7,5,2,6,3,5,3][x%9])
    if(h)block(x,7-h,1,1+2*h)
    else dot(x,7)
   }
   line(end,6,end,8)
   neutral()
  }
  if(variant===5){
   // Stylised AMP envelope. Fixed attack, sustain level and note length
   // between D and R. Space is shared by the two variable segments.
   const span=round(6*v/63), d=3+round((6+span)*.5), r=13+span
   line(0,12,2,0,d,6,d+3,6,r,12)
   stop(r,12)
   dot(13,15);line(12,16,14,16)
  }
  return px
 }
