from ana_test import *
import drum_layout as dr,sys
ty=int(sys.argv[1]);k=dr.types.index(ty)
N=dr.count(ty);w.slots=dr.slots[:N];w.raw=dr.raw
orig=h.set_mnm
def controls(t,p):
 orig(6,p);h.mem.put(M.FRAME+148,ty)
h.set_mnm=controls
def render(v,n=6,trigs=(0,)):
 x,t=play(mem,v,n,trigs=trigs)
 assert all(map(math.isfinite,x)) and max(map(abs,x))<1
 return x
patch=dr.defaults[k]
base=render(patch)
assert max(map(abs,base))>.05
for j in range(N):
 v=patch.copy();v[j]=dr.top[j] if j!=20 else 1
 if j==4 and not patch[3]:
  a=patch.copy();a[3]=v[3]=64;ref=render(a)
 else:ref=base
 delta=max(abs(x-y) for x,y in zip(ref,render(v)))
 print(dr.labels[k][j],delta,flush=True)
 assert delta>1e-6
for v in ([0]*N,dr.top[:N]):render(v)
voices=[]
for i in range(4):
 v=patch.copy();v[1]=i
 y=render(v,12,(0,7))
 if ty==5 and i==0:
  legacy=y
  continue
 if ty==5 and i==1:assert legacy==y
 assert any(y) and y not in voices
 voices.append(y)
print(N,'controls,',len(voices),'models, extrema and retrigger OK')
