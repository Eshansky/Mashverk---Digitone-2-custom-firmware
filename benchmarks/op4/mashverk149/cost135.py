from bench135 import *
from dnfw.waverider import dsp as D
from dnfw.perc import costs as cc
from statistics import mean
from pathlib import Path
import hashlib
print('SHA',hashlib.sha256(local127.dsp).hexdigest())
x=setup135()
print('fixed/guard',[ (j,x.r(D.GRAN_STATE_DM+0x700+j*4),x.r(D.WORST_DDR+4*(cc.MNM_BASE+j))) for j in range(20)])
def bench(tag,types,fl=0,fx=0,width=127):
 x=setup135();cost=[];peaks={};skipped=0
 for b in range(42):
  mode=b%12 if tag=='moving' else 11
  ctrl={0:62.14,2:36,4:0,5:119,6:100,7:mode,8:69.71,9:70,10:85,11:127,12:0,13:39,14:5,15:mode,17:104,18:127,20:89,22:43} if tag!='simple' else {}
  r,v,mask=play(x,b,types,fl=fl,fx=fx,controls=ctrl,width=width)
  cost.append(r); skipped|=mask
  for k,h in zip(types,v):peaks[k]=max(peaks.get(k,0),h)
  assert np.isfinite(floats(x,0x258f68,1024)).all()
 print(tag,len(types),fl,fx,'mean, max, start',*[round(k,3)for k in (mean(cost[22:]),max(cost[22:]),max(cost))], 'peaks',peaks,'skipped',hex(skipped),flush=True)
for tag,types in [('simple',[18]),('moving',[18]),('bus',[18,19]),('bus-M',[18]+[19]*15),('dual',[18]*16),('simple',[18]*16),('bus-8',[18]*8+[19]*8)]:
 bench(tag,types)
for fl,fx in [(8,0),(9,0),(10,0),(0,0x4000),(0,0x5000),(0,0x6000),(0,0x6080),(0,0x7000)]:
 bench('busfx',[18,19],fl,fx)
for t in [[18]*16,[18]+[19]*15]:
 bench('fx-heavy',t,10,0x6080)
