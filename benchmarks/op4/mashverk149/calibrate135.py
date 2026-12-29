from bench135 import *
from timed117 import P
import hashlib
print(hashlib.sha256(local127.dsp).hexdigest())
def arun(types,ctrl,source=0,fields=None,n=56):
 x=setup135()
 costs=[];peaks=[]
 for b in range(n):
  param=ctrl(b)
  c,v,s=play(x,b,types,source=source,controls=param)
  assert s==0
  costs.append(round(c/.00015));peaks.append(v)
 return np.array(costs),np.array(peaks)
def two(b):
 return {0:62.14,2:36,4:0,5:119,6:100,7:11,8:69.71,9:70,10:85,11:127,12:0,13:39,14:5,15:11,17:104,20:89,22:43}
solo,vc=arun([18],two)
bus,vb=arun([18]+[19]*15,two)
d=(bus-solo)/15
print('BUS full incremental/voice, max start, max steady, timed voice max',np.max(d),np.max(d[16:]),np.max(vb[:,1:]),'peak index',np.argmax(d),flush=True)
def stress(j):
 v=two(j)
 # Repeated phase increments near multiples of an even number of PCM samples.
 for i in [0,8]:
  v[i]=64+float(12*np.log2((2+(j//8)%8*2)*48000/2048/220))
  v[i+3]=0 if j%2 else 127
  v[20+i//4]=64
  v[i+7]=[9,10,11,11][j%4]
 return v
for f in (two,stress):
 a,b=arun([18]*16,f,n=80)
 print('CYCLE',f.__name__,'peak all voices',b.max(),'after warmup',b[16:].max(),'max total %',a.max()*100/P,'position',np.unravel_index(b.argmax(),b.shape),flush=True)
print('PASS')
