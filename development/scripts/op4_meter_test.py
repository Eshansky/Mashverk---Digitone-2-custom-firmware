"""One real DSP meter packet, looped into the ColdFire RX buffer."""
from op4_test import *
import op4_coldfire as cf
from dnfw.perc import guard as G
from dnfw.sampler import machines as SM
sy=json.loads((out/'hw41/symbols.json').read_text())
r=sharc_run.Runner(mem,dsp.SMP_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
for a,k in [(SM.TDM_PAGE,0),(G.SKIPMASK,4),(G.METER_NOW,(-100000)&0xffffffff),(G.IDLE_TOTAL,25000)]:poke(r.state,a,k)
assert fx.run(r,10000,fx.Fixups(),[dsp.PING_SW])[0]=='stop'
cf.u.mem_map(0x4e6df000,0x3000)
for k in range(64):
 offset=4*(16*(k//2)+14+k%2)
 cf.put(0x4e6df100+offset,word(r.state,SM.TDM_TX+offset))
cf.call(sy['smp_tdm'],0)
cpu,skip=[cf.call(sy[k]) for k in ('smp_dsp_load','smp_skipped_any')]
print('CPU',cpu,'SKIP',skip)
assert cpu==75 and skip==1
