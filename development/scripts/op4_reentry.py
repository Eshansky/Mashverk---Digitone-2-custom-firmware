"""Regression: same voice reallocated between PERC and OP-4, including slot 15."""
from op4_test import *
def check(t):
 h.t=t
 r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 for a,v in h.words.items():poke(r.state,a,v)
 for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS+4*t,live.bits(60.)),(P.BUFFERS+4*t,0x270000)]:poke(r.state,a,v)
 def run(typ,trig=True):
  h.mem.w.clear()
  h.set_mnm(typ,[])
  if typ==5:h.set_controls(0,live.defaults('TRX-BD'))
  if typ==6:
   a=M.FRAME+2+2*t
   h.mem.put(a&~3,60<<(8+8*(a&2)))
   for i,(slot,*_) in enumerate(params):h._half(M.frame_offset(slot),packed(i,patch))
  for a,v in h.mem.w.items():poke(r.state,a,v)
  poke(r.state,P.TRIG_WORD,(65536<<t) if trig else 0)
  r.state.pc_sw=dsp.PERC_SW
  status,pc,count=fx.run(r,150000,fx.Fixups(),[dsp.PING_SW])
  assert status=='stop',(status,pc,count)
  return [word(r.state,0x270000+j*4) for j in range(32)]
 drum=run(5)
 synth=run(6)
 assert any(synth)
 assert run(5)==drum
 assert run(6)==synth
 run(4,False)
 assert not any(run(6,False))
 assert run(6)==synth
 print('slot',t,'PERC/OP4 re-entry and idle OK')
for t in (0,15):check(t)
