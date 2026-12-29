"""Compare the triggered voices at first readiness and after both banks finish."""
from notes131 import *
from notes131 import setup as audio_setup
from paths129 import *
from pathlib import Path
from bank_time import selected
import drum_layout as dr
exec(Path(__file__).with_name('edges132.py').read_text().split('def run(d):')[0])
d=Both()
audio=em.fixture(131136)
for k in (1,2,12,63):sample(d,k,audio)
waves=wav(2)[1]
for k in (1,2,126,127):wt(d,k,waves,0)
def output(x):
 sounds=[]
 for b in range(64):
  f=e.frame(b,n=2,note=60)
  for j in range(2):
   f.header(FR.MACHINE,j,15 if j==0 else 18)
   values=[64,127,64,127,64,0,64,0,0,127,0,0] if j==0 else [64,100,45,127,64,0,0,0,64.07,80,65,126,64,0,0,0,0,0,0,0,64,0,0,0]
   for index,val in zip(dr.slots if j==0 else cy.slots,values):f.param(j,index,int(val*256))
  meter(x,audio_setup(f,b).to_bytes())
  assert not x.s.pcstk and not x.s.loopstk and not x.s.mem.r(G.SKIPMASK)
  sounds.append(np.stack([e.as_float(a) for a in e.allout(x)[1][:2]]))
 a=np.stack(sounds)
 assert np.isfinite(a).all()
 peaks=np.max(abs(a),axis=(0,2))
 print('voice peaks',peaks)
 assert min(peaks)>0.0001 and len(peaks)==2
 return a
def run(early):
 g=Unit(d);x=new()
 setup(g,{15:(15,127,0),4:(18,127,126)})
 for b in range(14000):
  if b%30==0:
   g.tick()
   if early and g.rd(g.symbols['wt_count'])==2:
    assert selected(g.ask)==({63,190,191},{63,190,191})
    assert g.rd(g.symbols['ready_count'])<4 and g.rd(g.symbols['phase'])==1 and g.status()[0]==5
    break
   if g.rd(g.symbols['cy']+196608+512)==6:
    assert not early and g.status()[4]==4 and g.rd(g.symbols['ready_count'])==4
    break
  if g.mem(g.symbols['dirty109'],8)!=bytes(8) or g.rd(g.symbols['wt_job'])==1:
   sync(g,x.s,b&1)
 else:raise AssertionError()
 assert d.counts()==(0,0)
 print('early',early,'block',b,'TWIN',g.rd(g.symbols['ready_count']),'CYCLE',g.status()[4])
 return output(x)
before=run(True);after=run(False)
print('Max error',np.max(abs(before-after)))
assert np.array_equal(before,after)
print('PASS simultaneous TWIN 64 and CYCLE 127 + 128, while loading vs complete. 64 audio blocks identical.')
