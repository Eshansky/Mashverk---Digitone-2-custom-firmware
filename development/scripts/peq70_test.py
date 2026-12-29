from ana_test import *
import peq70 as E,lpg_dsp as F
def run(x,knobs,track=0,ft=7):
 r=sharc_run.Runner(mem,F.SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 st=r.state
 h.mem.w.clear()
 h._half(180+2*track,ft)
 for k,v in zip(E.slots,knobs):
  h._half(M.frame_offset(k)+146*track,v<<8)
 for a,v in h.mem.w.items():poke(st,a,v)
 ptr=0x270000
 poke(st,P.BUFFERS+4*track,ptr)
 out=[];counts=[]
 for start in range(0,len(x),32):
  st.pc_sw=F.SW
  for j,v in enumerate(x[start:start+32]):poke(st,ptr+4*j,live.bits(v))
  status,pc,count=fx.run(r,25000,fx.Fixups(),[dsp.SMP_SW])
  assert status=='stop',(status,pc,count)
  counts.append(count)
  out.extend(struct.unpack('<f',struct.pack('<I',word(st,ptr+4*j) or 0))[0] for j in range(32))
 return out,counts
def ref(x,knobs):
 # Independent biquad coefficients, bilinear transform, DF2 transposed
 coeff=[]
 for i in range(3):
  a=10**(E.db(knobs[i])/40);g=E.warp(knobs[i+4])
  if i==0:
   d=1+g/a
   coeff.append(((1+g*a)/d,(g*a-1)/d,0,(g/a-1)/d,0))
  else:
   k=g/E.q(knobs[7 if i==1 else 3]);d=1+g*g+k/a
   coeff.append(((1+g*g+k*a)/d,2*(g*g-1)/d,(1+g*g-k*a)/d,2*(g*g-1)/d,(1+g*g-k/a)/d))
 z=[0.]*6
 for s in x:
  for i,(b0,b1,b2,a1,a2) in enumerate(coeff):
   y=s*b0+z[i*2];z[i*2]=s*b1-y*a1+z[i*2+1];z[i*2+1]=s*b2-y*a2;s=y
  yield max(-1,min(1,s))
if __name__=='__main__':
 x=[.125*math.sin(1.38*i)+.1*math.sin(.012*i)+.0625 for i in range(256)]
 for n,k in enumerate((E.defaults,[127]*8,[0]*8,[50,100,20,20,0,100,40,120],[84,82,102,77,65,57,90,114],[127,0,0,0,127,0,127,0],[0,127,127,127,0,127,0,127],[64]*8,[127,127,127,127,127,127,127,127])):
  o,count=run(x,k,track=(0,15,1,7,10,9,0,2,3)[n])
  err=max(abs(y-z) for y,z in zip(o,ref(x,k)))
  print(k,count,err,flush=True)
  assert err<1e-4
  if all(v==64 for v in k[:3]):assert list(map(live.bits,x))==list(map(live.bits,o))
 o,_=run([float('nan'),float('inf'),float('-inf')]+[.15]*93,[127]*8,track=9)
 assert all(math.isfinite(z) and abs(z)<=1 for z in o)
 print('PEQ PASS')
