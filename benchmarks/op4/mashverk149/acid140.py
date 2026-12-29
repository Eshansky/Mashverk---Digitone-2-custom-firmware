from bench135 import *
import math
class Old:
 p=p.parent/'wt139r'
 dsp=(p/'final7.bin').read_bytes()
def test(fw):
 x=Run(fw);put(x.x,0,tone())
 rms=[]
 for j in range(250):
  f=e.frame(j,n=8,note=57)
  for v in range(8):
   f.header(FR.MACHINE,v,18)
   for k,w in enumerate(ly.initial):f.param(v,ly.slots[k],int(256*(12 if k==1 else w)))
   freq=14*math.log2(220/32)
   drv=[0,0,0,0,44,44,127,127][v]
   res=[0,100,120,127,0,127,0,127][v]
   f.header(FR.FILTER,v,10)
   for i,w in enumerate([drv,freq,res,64,0,0,127,100,72,1,0,127,0,0]):f.param(v,66+i,int(w*256))
  x.go(setup(f,j).to_bytes());assert x.r(G.SKIPMASK)==0
  a=floats(x,0x257ee8,8*64).reshape(8,64)
  assert np.all(np.isfinite(a))
  if j>=150:rms.append(np.mean(a*a,axis=1))
 v=np.sqrt(np.mean(rms,axis=0))
 print(fw.__name__,'rms',v,'peak ratios dB',20*np.log10(v[[3,5,7]]/v[[0,4,6]]),flush=True)
 return v
a=test(Old);b=test(local127)
assert np.all(b[[3,5,7]]>a[[3,5,7]])
print('ACID peak change dB',20*np.log10(b/a),'PASS')
