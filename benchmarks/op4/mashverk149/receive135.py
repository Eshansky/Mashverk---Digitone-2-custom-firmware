"""Test remaining 4 sources both while the sample banks load and after completion."""
from pathlib import Path
import hashlib
p135=Path(__file__).parent
print(hashlib.sha256((p135/'final7.bin').read_bytes()).hexdigest())
before135=(p135/'early132.py').read_text().split('before=run(True)')[0]
exec(before135[:before135.index('def output(x):')])
from panels115 import init as defaults115
from sharc114 import capture
def output(x):
 m=capture(x)
 out=[]
 for b in range(72):
  f=e.frame(b,n=2,note=60)
  f.header(FR.MACHINE,0,source)
  f.header(FR.LEVEL,0,0)
  f.header(FR.MACHINE,1,19)
  f.param(1,32,0)
  f.param(1,43,110<<8)
  if source==15:values=[64,127,64,127,64,0,64,0,0,127,0,0]
  if source==18:values=[64,100,45,127,64,0,0,0,64.07,80,65,126,64,0,0,0,0,0,0,0,64,0,0,0]
  if source in (16,17):values=defaults115[source-16]
  for index,val in zip(cy.slots if source==18 else dr.slots,values):f.param(0,index,int(val*256))
  meter(x,audio_setup(f,b).to_bytes())
  assert not x.s.pcstk and not x.s.loopstk and not x.s.mem.r(G.SKIPMASK)
  assert len(m)==1
  out.append(m.pop())
 a=np.stack(out)
 peak=np.max(abs(a))
 print('source',source,'main peak',peak,flush=True)
 assert np.isfinite(a).all() and peak>1e-5
 return a
exec(before135[before135.index('def run(early):'):])
for source in (15,16,17,18):
 early=run(True)
 settled=run(False)
 assert np.array_equal(early,settled)
print('PASS TWIN, VECTOR, SPECTRAL, CYCLE into BUS. Early and settled MAIN captures equal.')
