"""Use actual stored defaults for all 4 stock sources and available init kits."""
from bench135 import *
from sharc114 import capture
import hashlib
print(hashlib.sha256(local127.dsp).hexdigest())
for k in range(15):
 if k==4:continue
 x=setup135();m=capture(x.x);src=wet=main=0;out=[]
 for b in range(46):
  f=e.make(b,[k])
  f.header(FR.LEVEL,0,0)
  f.header(FR.FILTER,0,0)
  f.header(FR.MACHINE,1,19)
  f.header(FR.LEVEL,1,100<<8)
  f.header(FR.NOTE,1,60<<8)
  f.header(52,1,100<<8)
  f.param(1,32,0);f.param(1,43,96<<8);f.param(1,90,110<<8)
  if b==1:f.trigger(1,masks=(34,38,40))
  x.go(setup(f,b).to_bytes())
  assert not x.r(G.SKIPMASK)
  a=m.pop();src=max(src,max(abs(floats(x,0x259f68))))
  wet=max(wet,max(abs(floats(x,0x258f68+256))));main=max(main,max(abs(a)))
  assert np.isfinite(a).all()
 print('source',k,'tap, return, MAIN peaks',np.round((src,wet,main),6),flush=True)
 assert wet>0 and main>0 and src>0,k
print('PASS stock and custom sources to BUS')
