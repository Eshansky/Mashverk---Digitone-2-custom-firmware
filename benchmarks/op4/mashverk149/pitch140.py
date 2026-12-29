"""Measure phase advance on the three CYCLE oscillators during a single held A (220 Hz)."""
from notes131 import *
from dnfw.perc import live
from candidate129 import syx,hashlib
print(syx.name,hashlib.sha256(syx.read_bytes()).hexdigest())
C=live.layout(sin=0).C
x=new()
put(x,0,tone())
v=ly.initial.copy();v[9]=82;v[17]=55
def phases():
 ptr=x.s.mem.r(C['sbase'])
 return [x.s.mem.r(ptr+i*4) for i in (14,20,26)]
j=0
def probe(a,b,c,oct=0):
 global j
 v[0]=64+a;v[8]=64+b;v[16]=64+c*(63/64 if c>0 else 1);v[18]=oct
 for r in range(6):
  old=phases();signal,cost,skipped=block(x,j,v)
  assert not skipped
  j+=1
 now=phases()
 hz=[((n-m)&(mod-1))*1500/mod for n,m,mod in zip(now,old,[2**30,2**30,2**32])]
 expected=220*2**(np.array([a,b,c])/12)
 print('TUNE',a,b,c,'measured',np.round(hz,4),'Hz','expected',np.round(expected,4))
 assert np.max(abs(np.array(hz)/expected-1))<0.0005
 return hz
probe(0,0,0);probe(0,0,-64);probe(0,0,12);base=probe(0,0,-12)
for j0,pitches in enumerate([(7,0,-12),(0,12,-12),(0,0,-24)]):
 hz=probe(*pitches)
 assert all(hz[k]==base[k] for k in range(3) if j0!=k)
assert probe(0,0,-12,127)==base
assert probe(7,0,-12)[1:]==probe(9,0,-12)[1:]
probe(0,0.07,-12)
print('PASS three independent pitch controls, global note reference and both legacy SUB registers')
