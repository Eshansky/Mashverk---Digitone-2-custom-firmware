from ana_test import *
import random
from pathlib import Path
assert w.defaults[15:]==[0,0,0,0,0,64,0]
def render(v,n=5,**kwargs):
 y,t=play(mem,v,n,**kwargs)
 assert max(abs(x) for x in y)<=.941
 return y
base=w.defaults.copy()
base[6]=35
x=render(base)
for j in range(15,22):
 v=base.copy();v[j]=96 if j!=20 else 0
 y=render(v)
 peak=max(abs(a-b) for a,b in zip(x,y))
 print(w.labels[j],peak,flush=True)
 assert peak>.005
for j in [15,16,17,18,19,21]:
 v=base.copy();v[j]=127
 render(v,3)
v=base.copy();v[4]=0
x=render(v);v[17]=100
assert x!=render(v)
v=base.copy();v[6]=0
x=render(v);v[20]=127
assert x==render(v)
print('SUB FM independent of SUB level, COLOR isolated OK',flush=True)
rng=random.Random(855)
changes=[[rng.randrange(z+1) for z in w.top] for n in range(40)]
changes[:3]=[w.top,[0]*22,w.defaults]
render(base,len(changes),changes=changes,trigs=(0,4,19,27,34))
print('40 parameter changes OK')
