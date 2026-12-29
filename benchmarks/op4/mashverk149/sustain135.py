"""2 seconds real-time equivalent with simultaneous retriggers and moving controls."""
from bench135 import *
from sharc114 import capture
import hashlib
print(hashlib.sha256(local127.dsp).hexdigest())
def sustained(tag,types):
 x=setup135();main=capture(x.x);loads=[];skips=0;peaks=[];guard=0
 for b in range(3000):
  step=b*8//1500
  word=1 if b==1 or b>1 and (b-1)*8//1500!=step else 2+(b-2)%8
  if b==0:word=0
  ctrl={0:62.14,2:(b//10)%128,4:0,5:105,6:100,7:11,8:69.71,9:70,10:127-(b//14)%128,11:127,12:0,13:39,14:5,15:11,17:104,20:89,22:43}
  c,voice,mask=play(x,word,types,source=step%8,width=127-abs((b%254)-127),fl=10,fx=0x6080,controls=ctrl,srclev=0 if 19 in types else 100)
  a=main.pop()
  assert np.isfinite(a).all() and not x.r(G.BLOWN_COUNT)
  peaks.append(max(abs(a)));loads.append(c)
  skips|=mask;guard=max(guard,x.r(G.SKIPS))
  if b%500==499: print(tag,b+1,'avg, peak',np.mean(loads),max(loads),'skip mask',hex(skips),'skip count',guard,'nonzero blocks',np.count_nonzero(peaks),flush=True)
 assert max(peaks)>0.0001 and not skips and not guard
 print(tag,'mean, p99, max',np.mean(loads),np.quantile(loads,.99),max(loads),'skips',guard,flush=True)
sustained('8 CYCLE + 8 BUS with ACID and DUB on returns',[18]*8+[19]*8)
sustained('16 CYCLE with ACID and DUB',[18]*16)
print('PASS 6000 frames, 16 simultaneous retriggers per scene, finite audio, no skips')
