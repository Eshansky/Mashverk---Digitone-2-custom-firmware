from ana_test import *
import drum_layout as dr
from drum_demo import voice
orig=h.set_mnm
w.slots=dr.slots;w.raw=dr.raw
for k,t in enumerate(dr.types):
 def controls(_,p):
  orig(6,p);h.mem.put(M.FRAME+148,t)
 h.set_mnm=controls
 w.slots=dr.slots[:dr.count(t)]
 for j in range(4):
  v=dr.defaults[k].copy();v[1]=j
  x,_=play(mem,v,5)
  y=list(voice(k,j,160/48000))
  assert max(abs(i-u) for i,u in zip(x,y))<.005,(k,j,max(abs(i-u) for i,u in zip(x,y)))
  print(dr.models[k][j],max(abs(i-u) for i,u in zip(x,y)),x[:2],y[:2],flush=True)
