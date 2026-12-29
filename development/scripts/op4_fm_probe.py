"""FM Tone A/B: stock section 7 vs OP4 on the exact same frames."""
from pathlib import Path
import tempfile,math,json,struct,hashlib
import synth_lab as lab
from emu_cushion import R as m,fx,dsp,m2,m4,FR,PP
dk=m.m1.Digikit(Path('../emulator/digikit-6f812e9'))
fx.bind('../emulator/digikit-6f812e9/tools')
m4.IMAGE=Path('../firmware/Digitone_II_OS1.11.syx').resolve()
stock=m.m1.dn2_section7(m4.IMAGE)
sound,machines=m4.init_sound(m4.IMAGE)
image=lab.load(Path('../builds/OP4-HW14-candidate.syx').read_bytes()).container.find(7).unpack()
with tempfile.TemporaryDirectory(dir=m.OUT) as tmp:
 snap,source=m.snapshot_path(dk,stock,Path(tmp))

state=m.init_on(snap,source,m.Image(dk,stock),warm=True)
top=m2.word_reg(state,'I7')
for b in range(3):
 f=m.base_frame(sound,machines,t0=0)
 for t in range(16):
  f.header(FR.MACHINE,t,0);f.header(FR.NOTE,t,60<<8);f.sound(t,machines[0])
  if t<8:
   if b==1:f.trigger(t,masks=(34,)+tuple(36+2*i for i in range(3) if t&(1<<i)))
  else:
   if b==1:f.trigger(t)
   f.param(t,25,(t-8)<<8)
   f.param(t,35,8<<8);f.param(t,39,8<<8)
 r=m4.unpack_call(state,f.to_bytes(),i7=top)
 def at(r):
  for t in range(16):
   v=m2.floats(r.state,m2.word(r.state,PP.BUFFERS+4*t),32)
   print(t,sum(not math.isfinite(x) for x in v),round(max(map(abs,v)),4))
 res=fx.run(r,8000000,m.fixups({m.LOOP_RESUME:at}))
 assert res[0]=='halt' and res[1].pc_sw==m4.UNPACK_RETURN
 state=r
