from ana_test import *
import west_layout as sc
w.slots=sc.slots;w.raw=sc.raw
orig=h.set_mnm
h.set_mnm=lambda t,k:orig(10,k)
def audio(v,n=6,**kwargs):
 x,t=play(mem,v,n,**kwargs)
 print('peak',max(map(abs,x)),'steps',t[:4],flush=True)
 assert max(map(abs,x))<=.951
 return x
if __name__=='__main__':
 import math
 ref=audio(sc.defaults)
 for j in range(16):
  v=sc.defaults.copy()
  v[j]=0 if j==6 else sc.top[j]
  assert max(abs(a-b) for a,b in zip(ref,audio(v)))>1e-5,j
 for v in ([0]*16,sc.top):
  assert all(map(math.isfinite,audio(v)))
 print('WEST all 16 controls and extrema OK')
