from synth_lab import *
import diff54 as df
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke,word
fx.bind('../emulator/digikit-6f812e9/tools')
start=df.SW+len(df.objects()[0])//2
r=sharc_run.Runner(sharcldr.LoadedMemory.from_stream(Path('../benchmarks/op4/op4.bin').read_bytes()),start,regs={'M6':1,'M14':1,'R4':0x8005912c,'R12':32,'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
def asfloat(w):return struct.unpack('<f',struct.pack('<I',w))[0]
wet=0
for b in range(50):
 amt=0 if b in [0,27] else 127 if b<27 else 50
 if not amt:
  z=[[[0.]*n for n in lens] for lens in df.LENS];wet=0
 poke(r.state,df.CTRL,amt)
 for ch in range(2):
  for i in range(32):poke(r.state,0x80459130+128*ch+4*i,0x3f800000 if not i and b in (0,1,29) else 0)
 r.state.pc_sw=start
 status,pc,n=fx.run(r,30000,fx.Fixups(),[0xb83f75])
 if b<3:print(status,hex(pc),n,word(r.state,df.AGE),asfloat(word(r.state,df.WET)))
 assert pc==0xb83f75
 step=(amt/127-wet)/256
 for i in range(32):
  wet+=step
  for ch in range(2):
   x=v=float(not i and b in (0,1,29))
   if amt:
    for buf in z[ch]:
     y=buf.pop(0)-.625*v
     buf.append(v+.625*y)
     v=y
   actual=asfloat(word(r.state,0x80459130+128*ch+4*i))
   assert abs(actual-(x+wet*(v-x)))<1e-5,(b,i,ch,actual,x+wet*(v-x))
print("stereo OK")
for ping in [0,256]:
 for a in [0,1,65,127]:
  poke(r.state,0x25ce94,((ping|(0x4400|a if a else 0))<<16))
  poke(r.state,0x25ce98,0x4500)
  r.state.pc_sw=0x1c2e81
  status,pc,n=fx.run(r,30000,fx.Fixups(),[0x1c2e84])
  val=r.state.uregs[fx.UREG_CODES['R0']].value
  print(a,ping,word(r.state,df.CTRL),hex(val))
  assert word(r.state,df.CTRL)==a and val==0x45000000|ping
