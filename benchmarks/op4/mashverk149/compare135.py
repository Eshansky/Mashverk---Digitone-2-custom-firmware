from bench135 import *
from pathlib import Path
import hashlib,types
from timed117 import tc
class Old:
 dsp=(p.parent/'wt134out/final7.bin').read_bytes()
 p=p.parent/'wt134out'
class Previous:
 dsp=(p/'pre135.bin').read_bytes()
class PrePath:
 def __truediv__(self,k):
  assert k=='final.snap.gz'
  return p/'pre137.snap.gz'
Previous.p=PrePath()
def run(fw,t,styles):
 x=Run(fw);rng=np.random.default_rng(135)
 for k,count in [(0,3),(127,5)]: put(x.x,k,rng.integers(-32768,32767,count*2048,dtype='i2'))
 audio=[];loads=[];peaks=[];ddr=[]
 for j in range(82):
  c,v,s=play(x,j,t,controls=styles(j))
  audio.append(floats(x,0x257ee8,len(t)*64));loads.append(c);peaks.append(v);ddr.append(tc.lib.hits114(4))
  assert s==0
 a=np.stack(audio);assert np.isfinite(a).all() and abs(a).max()>0
 print(fw.__name__,t[:2],len(t),np.round([max(loads),np.mean(loads[22:]),np.max(peaks),np.mean(ddr)],3),hashlib.sha256(a.tobytes()).hexdigest()[:14],flush=True)
 return a
for types,style,base in [([18]*16,lambda j:{0:69.22,2:(j*7)%128,4:0,5:48,6:96,7:j%9,8:49.13,9:72,10:47,11:127,12:2,13:92,14:34,15:6,17:46,19:127,20:110,22:51},Old),([18]*4,lambda j:{7:11,15:11,5:74,6:113,14:2,13:40,9:93,11:127,12:0,4:0,10:j%128},Previous),([6,7,8,9,10,11,12,13,14,15,16,17,18],lambda j:{},Old)]:
 a=run(base,types,style);b=run(local127,types,style)
 assert np.array_equal(a,b),(np.max(abs(a-b)),np.where(a!=b)[0][:5])
print('PASS bit-exact')
