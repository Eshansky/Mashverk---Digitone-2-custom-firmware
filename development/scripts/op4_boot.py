"""Start PERC with no ColdFire packets, no host table writes and no warm-up."""
from op4_test import *
r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
base=h.L.md.tables
for k in range(core.Z_N//core.Z_PER_BLOCK):
 r.state.pc_sw=dsp.PERC_SW
 status,pc,count=fx.run(r,600000,fx.Fixups(),[dsp.PING_SW])
 assert status=='stop',(status,pc,count)
 got=word(r.state,h.L.md.C['fill'])
 print(k,got,count,flush=True)
 assert got==(k+1)*core.Z_PER_BLOCK
for i in range(core.Z_N):
 a=base+4*i
 assert word(r.state,a)==h.words.get(a,0),(i,word(r.state,a),h.words.get(a))
print('Cold boot MD tables OK',core.Z_N)
