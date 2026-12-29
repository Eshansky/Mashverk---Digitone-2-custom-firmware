"""Polyphonic CYCLE voices mapped to hardware tracks, BUS on a different track."""
from bench135 import *
from sharc114 import capture
import hashlib
print(hashlib.sha256(local127.dsp).hexdigest())
def render_scene(ids,notes,read=13):
 x=setup135();m=capture(x.x)
 out=[];tap=[]
 for b in range(112):
  n=len(ids)
  f=e.frame(b,n=n,note=60)
  for j,t in enumerate(ids):
   f.header(FR.LEVEL,j,(0 if t!=4 else 100)<<8)
   f.header(FR.MACHINE,j,18 if t!=4 else 19)
   if t!=4:
    f.header(FR.NOTE,j,notes[j]<<8)
    for s,val in zip(ly.slots,ly.initial): f.param(j,s,val<<8)
    f.param(j,ly.slots[1],48<<8)
   else:
    f.param(j,32,read<<11);f.param(j,43,104<<8)
  setup(f,b)
  for j,t in enumerate(ids):f.put(2650+2*j,t)
  x.go(f.to_bytes())
  assert not x.r(G.SKIPMASK) and not x.r(G.BLOWN_COUNT)
  out.append(m.pop());tap.append(floats(x,0x259f68+256*read))
 a=np.stack(out);q=np.stack(tap)
 print('tracks',ids,'notes',notes,'source',read+1,'max pre-level and MAIN',abs(q).max(),abs(a).max(),flush=True)
 assert np.isfinite(a).all()
 return a,q
a,aq=render_scene([13,4],[57])
b,bq=render_scene([13,4],[69])
d,dq=render_scene([13,13,4],[57,69])
other,oq=render_scene([13,14,4],[57,69])
swap,sq=render_scene([4,13,13],[60,69,57])
assert np.max(abs(d))>0 and np.max(abs(a-b))>0
assert np.allclose(dq,aq+bq,atol=1e-6)
assert np.allclose(other,a,atol=1e-6)
assert np.allclose(swap,d,atol=1e-6)
print('PASS two notes summed pre-level, other track isolated and BUS independent of voice order')
