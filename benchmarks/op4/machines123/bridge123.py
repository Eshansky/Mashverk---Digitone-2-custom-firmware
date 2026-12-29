"""Run the released CF LFO path and pass all 16 multiplexed lanes to SHARC."""
from live105 import *
import smoke as ss
import numpy as np
import candidate123 as package
assert file.resolve()==package.syx.resolve()
initialize()
dspRun=ss.Run(package)
out=ss.capture(dspRun.x)
for i in range(16):
 call(env['select97'],snd(i),0,6+(i&1))
 val(i,127,64)
 lfo(i,i%3,127,80 if i&2 else 64)
memory=bytes(u.mem_read(buf+34,202*16))
stores=[row(snd(i)) for i in range(16)]
def checktype(i):
 return 0x6080 if i&1 else 0x6000
cost=[]
for j in range(128):
 evaluate()
 cmd=transmit()
 assert all((w&0xf080)==checktype(i)for i,w in enumerate(cmd))
 if j%8==0:
  c=[w&127 for w in cmd]
  if j==0:print('Mix via 3 LFOs',c)
  assert all(v==64 or i&2 for i,v in enumerate(c))
  if not j:assert all(v>64 if i&2 else v==64 for i,v in enumerate(c))
 f=ss.e.make(2,[6]*16)
 for i,w in enumerate(cmd):
  f.header(ss.FR.MACHINE,i,6);f.header(ss.FR.LEVEL,i,90<<8);f.header(ss.FR.NOTE,i,(39+i*2)<<8)
  f.header(ss.FR.FILTER,i,8+i%3)
  if j in (1,64):f.trigger(i,masks=(34,38,40))
  f.put(298+146*i,w)
 cost.append(dspRun.go(ss.setup(f,j).to_bytes()))
 assert not dspRun.r(ss.G.SKIPMASK) and not dspRun.r(ss.G.BLOWN_COUNT)
 assert np.isfinite(out.pop()).all()
 if j%8==7:
  for i in range(16):
   assert dspRun.r(0x200de000+i*256)==cmd[i]&0xf180
   assert dspRun.r(0x200de048+i*256)==c[i],(i,c[i],dspRun.r(0x200de048+i*256))
   assert dspRun.r(ss.l.STATE+128*i+28)==8+i%3
assert memory==bytes(u.mem_read(buf+34,202*16))
assert stores==[row(snd(i)) for i in range(16)]
print('Mean / peak',round(100*float(np.mean(cost[32:]))/ss.P,2),round(100*max(cost)/ss.P,2))
print('LFO to CF bus to SHARC, 16 voices and 128 frames with 3 filters. Kit and mirrors intact PASS')
