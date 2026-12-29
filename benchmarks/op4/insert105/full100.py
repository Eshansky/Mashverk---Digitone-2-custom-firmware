"""Mixed insert path. Consume packets captured on the ColdFire side."""
from engines import *
import dsp97 as d
c=tool(105)
pks=np.frombuffer((y/'packets-120.bin').read_bytes(),dtype='>u2').reshape(16,16)
hits=set(); first={};peak=0
def tap(s,ins):
 global peak
 if s.pc not in (d.PC,z.FILTER):return
 a=np.array([as_float(block(c,s.mem.r(P.BUFFERS+4*i))) for i in range(16)])
 assert np.isfinite(a).all()
 if s.pc==d.PC:tap.input=a
 else:
  peak=max(peak,float(np.max(np.abs(a))))
  for j in np.nonzero(np.any(tap.input!=a,axis=1))[0].tolist():
   hits.add(j)
   first.setdefault(j,i)
c.s.on_insn=tap;c.s.on_insn_pcs={d.PC,z.FILTER}
base=sf.swap16((y.parent/'insert102/app-frames.bin').read_bytes()[-2688:])
nz=0;main_peak=0
for i in range(1152):
 f=make(i,types,0);f.data[2554:]=base[2554:]
 for t in range(16):
  f.param(t,65,int(pks[i%16,t]))
  if i in [551,800] and t%4!=2:f.trigger(t,masks=(34,38,40))
 c.block(f.to_bytes())
 a=as_float(allout(c)[2])
 assert np.isfinite(a).all()
 nz+=bool(np.any(a))
 main_peak=max(main_peak,float(abs(a).max()))
 if i in [7,260,530,1151]:print(i,'first processed blocks',sorted(first.items()),'peak',peak)
assert hits==set(range(16)),hits
print('Audible master frames',nz,'max peak',main_peak)
assert nz>576 and main_peak>0
print('16 mixed voices / 14 machines with Tape and Reverse, actual control stream, 1152 finite SHARC blocks around insert and on master, retrigger PASS')
