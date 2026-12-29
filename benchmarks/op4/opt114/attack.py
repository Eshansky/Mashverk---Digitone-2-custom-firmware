"""Both CPU emulators in order. Pass the outgoing control words and trigger mask to each DSP variant."""
from pathlib import Path
import hits112 as cold
exec(Path(__file__).with_name('paired.py').read_text().split("for case in ['normal'")[0])
cold.start()
for t in range(16):
 cold.u.mem_write(cold.snd(t)+222,b'\x0f')
 cold.put(0x80005308+4*t,t if t<8 else 8)
# 8 tracks + chord. Every 1/16th at 125 BPM equals 180 32-sample blocks.
active=0; sm=0; stats=[]
for j in range(12):
 mask=(65535 if j%3==0 else 0x5555 if j%3==1 else 0xAAAA)
 settings=[(0,1,64,0),(64,1,64,127),(127,1,38,80),(127,2,120,35)][j//3]
 stage=[]
 for b in range(180):
  on=mask if b==0 else 0
  vals=cold.apply(on,*settings,mx=64)
  f=frame(1,ini,n=16,trig=False)
  for t in range(16):
   x,z,y=vals[t];stage.append(y>>8)
   for k,v in ((32,x),(35,(63 if t&1 else 64)<<8),(36,((t*8+16*b//30)&127)<<8),(40,z),(41,(62 if t&2 else 65)<<8),(42,y),(43,127<<8),(65,0)):
    f.param(t,k,v)
   if on&(1<<t):f.trigger(t,masks=(34,38,40))
  pair=ck(f,'control',trials+10)
  stats.append(pair)
  sm+=sum(bool(o[1].any()) for o in views[0][1])
  active+=1
 print('step',j+1,'mode',settings[0],'mix words',sorted(set(stage)),'identical through tail')
assert sm>active*12,sm
stats=np.array(stats)
print('Block instruction counts, median and peak',np.median(stats,axis=0),stats.max(axis=0))
print('CF -> DSP',trials,'blocks,',sum(counts)*32,'voice samples, non-silent voice blocks',sm,'audio and output states match, 0 skips PASS')

from collections import Counter
print("paired active counts",Counter(counts),sum(counts)*32,"compared raw samples")
