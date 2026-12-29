from fixture import *
import local123 as new
import candidate122 as base
from fx100 import fx
import lpg_dsp as l
def standard(m):return [q[3] for q in fx[m-3][1]]
def frame(j,m,k,n=1,syn=6,v=None,pars=None,trig=None):
 f=e.make(2,[syn]*n)
 for t in range(n):
  f.header(FR.MACHINE,t,syn);f.header(FR.NOTE,t,(45+t*2)<<8);f.header(FR.LEVEL,t,98<<8)
  f.header(FR.FILTER,t,k)
  if pars is None:pars=[40,58,88,96,0,0,36,90,42,1]
  f.sound(t,{66+i:r<<8 for i,r in enumerate(pars)})
  if trig or (trig is None and j%192==1):f.trigger(t,masks=(34,38,40))
  elif j%192==158:f.trigger(t,masks=(36,))
  if m in (6,7):
   w=list(v if v is not None else standard(m))
   if m==7:
    cnt=w[0];units=12+cnt*cnt*14400//16129 if w[4]==0 else min(16383,(900000*[3,6,8,12,16,24,32,48,64,72,96,144][(cnt*12)>>7]+7200)//14400)
    w[0]=units&127;w[4]=units>>7
   word=(0x6000 if m==6 else 0x6080)|(j%8)<<9|w[(j+7)%8]
  else:word=m
  f.put(298+146*t,word)
 return setup(f,j).to_bytes()
if __name__=='__main__':
 for m,k in [(0,0),(6,0),(7,0),(0,8),(0,9),(0,10),(6,8),(7,10)]:
  x=Run(new);c=capture(x.x);cost=[];a=[]
  for j in range(48):
   cost.append(x.go(frame(j,m,k)))
   a.extend(c.pop())
   if j==11:
    print(m,k,'fx',hex(x.r(0x200de000)),[x.r(0x200de000+4*q) for q in range(11,19)],'ft',x.r(l.STATE+28),'pos',x.r(0x200de000+88),flush=True)
    if m:assert x.r(0x200de000)==(0x6000 if m==6 else 0x6080)
    if k:assert x.r(l.STATE+28)==k
  assert np.isfinite(a).all() and np.abs(a).max()>0
  print('max',round(float(np.max(np.abs(a))),5),'cost',int(np.mean(cost[9:])),hashlib.sha256(np.array(a).tobytes()).hexdigest()[:9])
