const fs=require('fs')
eval(fs.readFileSync('../../WAVE-lab/engine.js','utf8')+`
const out=Buffer.alloc(8192+512)
for(let m=0;m<3;m++)for(let h=1;h<=15;h++){
 const [u,v]=basis(h===1?0:m,h)
 // Increase the contribution of the wavelet residual outside the aligned bin.
 if(h>1 && m){
  v[h]*=m===1?.59:.38
  if(m===2 && h*2<=15)v[2*h]-=.9
  if(m===2 && h*3<=15)u[3*h]+=.75
 }
 let norm=0
 for(let k=1;k<=15;k++)norm+=u[k]**2+v[k]**2
 for(let j=0;j<32;j++){
  let x=0
  for(let k=1;k<=15;k++)x+=u[k]*cos[k*j*16%512]-v[k]*sin[k*j*16%512]
  // Dark harmonic bank / hollow D4 / bright Walsh with octave clusters.
  const amp=h===1?1:m===0?1:m===1?(h%2?1.18:.56):Math.min(1.6,h/5)
  out.writeFloatLE(amp*x/Math.sqrt(norm),m*2048+h*128+j*4)
 }
}
// Pulse centred at 1/4 period. Its first partial is in phase with FUND.
for(let h=1;h<=15;h++)for(let j=0;j<32;j++)
 out.writeFloatLE(Math.cos(TAU*h*(j/32-.25)),6144+h*128+j*4)
const peaks=(x,s)=>Math.exp(-.5*(x/s)**2)
const gains=[
 h=>(2/h)**1.85,
 h=>.04+1.3*peaks(h-3,.6)+1.55*peaks(h-8,.85)+.68*peaks(h-12,.68),
 h=>3/h,
 h=>h%2?5/h:0,
 h=>Math.sin(Math.PI*h/4)*4/h,
 h=>1,h=>1,
 h=>({2:.72,5:1.55,9:1.28,13:.88,14:.32}[h]||0)
]
for(let i=0;i<8;i++){
 const a=8192+64*i
 out.writeUInt32LE(0x200B1000+[0,0,0,0,3,1,2,0][i]*2048+256,a)
 for(let h=2;h<=15;h++)out.writeFloatLE(gains[i](h),a+4*h)
}
fs.writeFileSync('scripts/wave_bank.bin',out)`)
