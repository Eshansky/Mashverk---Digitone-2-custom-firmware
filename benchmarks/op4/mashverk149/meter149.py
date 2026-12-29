"""Offline meter ambiguity: feed a held status packet while the DSP sends no new frames."""
from scene148 import *
fresh();setup136();tables()
x=runner(local127)
for j in range(18):
 x.go(packet144(18,j,1))
 if rx(x,j):break
else:raise AssertionError('No real DSP telemetry from snapshot')
buf=np.frombuffer(u.mem_read(0x4e6df100+(j&1)*2048,2048),dtype='>u4').copy()
idx=[16*(i//2)+14+(i&1) for i in range(64)]
shift=0 if int(buf[14])&65535==SM.POS_MAGIC else 8
words=[(int(buf[k])>>shift)&65535 for k in idx]
assert words[0]==SM.POS_MAGIC and sum(words[:-1]+[0x1d0f])%65536==words[-1]
words[18]=520;words[63]=(sum(words[:63])+0x1d0f)%65536
for i in [18,63]:buf[idx[i]]=(int(buf[idx[i]])&~(65535<<shift))|(words[i]<<shift)
u.mem_write(0x4e6df100,buf.tobytes())
p0=rd(sysym['smp_periods']);d0=x.s.icount
for j in range(1650):
 call(sysym['smp_tdm'],0)
 if j in (755,1001,1649):
  reading=call(sysym['smp_dsp_load'])
  print('held TDM, ColdFire periods',rd(sysym['smp_periods'])-p0,'DSP instructions',x.s.icount-d0,'displayed CPU',reading)
  assert reading==52 and x.s.icount==d0
print('Frozen telemetry can hold 52% PASS')
