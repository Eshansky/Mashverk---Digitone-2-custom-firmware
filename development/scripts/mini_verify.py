from ana_test import *
import mini_layout as a
w.slots=a.slots;w.raw=a.raw
orig=h.set_mnm
h.set_mnm=lambda t,k:orig(11,k)
def audio(v):
 x,t=play(mem,v,5)
 assert all(math.isfinite(z) and abs(z)<=.951 for z in x)
 print(v,max(map(abs,x)),max(t),flush=True)
 return tuple(x)
z=[64,0,127,0]*3+[0]*4
assert not any(audio(z))
for k in (0,4,8):
 v=z.copy();v[k+3]=127
 tests=[]
 for i in range(4):
  v[k+1]=i
  tests.append(audio(v))
 assert len(set(tests))==4 and all(any(x) for x in tests)
 v[k+2]=0
 assert audio(v)!=tests[3]
 v[k]+=12
 assert audio(v)!=tests[3]
assert audio(z[:12]+[127,0,0,0])!=audio(z[:12]+[127,127,0,0])
audio(a.top)
print('MINI 3 oscillators, silence, shapes, PW, noise and extremes OK')
