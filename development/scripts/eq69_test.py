from ana_test import *
import eq69 as E,lpg_dsp as F
def run(x,knobs,track=0,ft=7):
 r=sharc_run.Runner(mem,F.SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 st=r.state
 h.mem.w.clear()
 h._half(180+2*track,ft)
 for k,v in zip((67,68,66,69,72,71,74,73),knobs):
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
 a,b,c,d,e,f,g,h=knobs
 lp=E.LF[E.pick(a,4)];hp=E.CUT[E.pick(g,3)]
 poles=[E.pole(lp*1.35),E.pole(lp*3.4),E.pole(hp)]
 gains=[E.gains(b)[0],E.gains(c)[1],E.gains(h)[1]]
 peak=E.gains(f)[0]
 k,t=E.peak(E.HF[E.pick(e,7)],d)
 z=[0.,0.,0.];z1=z2=0.
 for s in x:
  y=s
  for i in range(3):
   v=poles[i]*(s-z[i]);l=z[i]+v;z[i]=l+v
   y+=gains[i]*(s-l if i==2 else l)
  m=t*s+z1;z1=k*m+z2;z2=(2*t-1)*m-t*s
  yield max(-1,min(1,y+peak*m))
if __name__=='__main__':
 x=[.125*math.sin(1.38*i)+.1*math.sin(.012*i)+.0625 for i in range(192)]
 for n,k in enumerate(([0]*8,[127]*8,[0,100,20,20,0,100,40,120],[84,82,102,77,65,57,90,114],[127,0,0,0,127,0,127,0],[0,127,127,0,0,127,0,127])):
  o,count=run(x,k,track=(0,15,1,7,10,9)[n])
  err=max(abs(y-z) for y,z in zip(o,ref(x,k)))
  print(k,count,err,flush=True)
  assert err<1e-5
  if not any(k[i] for i in [1,2,5,7]):assert list(map(live.bits,x))==list(map(live.bits,o))
 o,_=run([float('nan'),float('inf'),float('-inf')]+[.15]*93,[127]*8,track=9)
 assert all(math.isfinite(z) and abs(z)<=1 for z in o)
 print('EQ PASS')
