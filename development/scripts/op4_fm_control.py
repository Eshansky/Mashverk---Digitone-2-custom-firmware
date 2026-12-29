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
def run(section):
 state=m.init_on(snap,source,m.Image(dk,section),warm=True)
 top=m2.word_reg(state,'I7')
 rows=[]
 for b in range(3):
  f=m.base_frame(sound,machines,t0=4)
  for t,note in enumerate([36,43]):
   f.header(FR.MACHINE,t,0);f.header(FR.NOTE,t,note<<8);f.sound(t,machines[0])
   if b==1:f.trigger(t)
  r=m4.unpack_call(state,f.to_bytes(),i7=top)
  row={}
  def watch(label):
   def at(r):
    def w(a):return m2.word(r.state,a) or 0
    data=b''.join(struct.pack('<32I',*(w(w(PP.BUFFERS+4*t)+j*4) for j in range(32))) for t in range(2))
    row[label]=[hashlib.sha256(data).hexdigest(),sum(not math.isfinite(x) for x in struct.unpack('<64f',data))]
   return at
  res=fx.run(r,8000000,m.fixups({m.LOOP_RESUME:watch('voice')}))
  assert res[0]=='halt' and res[1].pc_sw==m4.UNPACK_RETURN
  watch('post')(r);rows.append(row);state=r
  print(b,row,flush=True)
 return rows
a=run(stock);b=run(image)
print('stock == OP4',a==b)
assert a==b
