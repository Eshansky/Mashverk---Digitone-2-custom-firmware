from bench135 import *
import hashlib
print('DSP',hashlib.sha256(local127.dsp).hexdigest())
x=setup135();peak=0;loads=[]
for j in range(336):
 f=e.frame(j,n=16,note=57,trig=False)
 for i in range(16):
  f.header(FR.MACHINE,i,18)
  f.header(FR.FILTER,i,10)
  if j%22==1:f.trigger(i,masks=(34,38))
  for k,w in enumerate(ly.initial):f.param(i,ly.slots[k],int(256*({1:120,2:73,9:80,11:127,17:93}.get(k,w))))
  cutoff=([0,127][j%2] if i<4 else (j*(i%5+1)+i*8)%128)
  drive=(0,64,120,127)[i%4]
  for k,w in enumerate([drive,cutoff,127,64,0,0,127,100,72,1,0,127,0,0]):f.param(i,66+k,w<<8)
 loads.append(x.go(setup(f,j).to_bytes())*.00015)
 a=floats(x,0x257ee8,16*64)
 assert not x.r(G.SKIPMASK) and np.isfinite(a).all()
 peak=max(peak,float(abs(a).max()))
print('16 ACID sweep, full RES, fast jumps, notes, signal peak',peak,'load peak',round(max(loads),3))
assert 0<peak<2 and max(loads)<95
print('PASS ACID LP sweep with repeated triggers, zero skips')
