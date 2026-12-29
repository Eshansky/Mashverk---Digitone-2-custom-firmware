"""Instrument the two EMUCLK reads around an isolated HW80 or HW81 render. No firmware edits."""
import synth_lab
import emu_cushion as ec
from ana_test import *
from dnfw.perc import guard as G
from dnfw.md import machines as mm
import wave_layout,chip_layout,cz17_layout,west_layout,sys
from dnfw.image import bootstream
from op4_dsp import patch
from op4_layout import tops
from random import Random
from patches82 import patch82,pitch
image=load(Path('../builds/HW81/DN2-HW81-OS1.11.syx').read_bytes()).container.find(7).unpack()
assert image==Path('../backups/pre-hw82/op4.bin').read_bytes()
print('DSP',hashlib.sha256(image).hexdigest(),flush=True)
mem=sharcldr.LoadedMemory.from_stream(image)
old=dsp.objects()['perc'];new=bootstream.read_span(image,dsp.PERC_L2_LOAD,len(old))
ops={old[j-4:j] for pc,reg in ec.clock_sites() if 4<=(j:=(pc-dsp.PERC_SW)*2)<len(old) and reg=='R8'}
sites=[dsp.PERC_SW+i//2+2 for i in range(0,len(new),2) if new[i:i+4] in ops]
assert len(sites)==2
import drum_layout as dr
counts,undo=ec.R._count_memory()
def test(ty):
 h.mem.w.clear()
 h.set_mnm(ty,[])
 r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 for a,v in (h.words|h.mem.w).items():poke(r.state,a,v)
 for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,v)
 result=[];audio=bytearray()
 def clock(r):
  x=int(r.steps_n+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
  ticks.append(x);r.state.uregs[fx.UREG_CODES['R8']]=fx.Const(x)
 fix=fx.Fixups();fix.hooks={pc:clock for pc in sites}
 for b in range(112):
  h.mem.w.clear()
  h._half(2,pitch(b)<<8);h._half(52,[1,80,127][b%3]<<8)
  for s,x in patch82(ty,b).items():h._half(M.frame_offset(s),x)
  for a,v in h.mem.w.items():poke(r.state,a,v)
  poke(r.state,P.NOTE_CELLS,live.bits(float(pitch(b))))
  poke(r.state,P.TRIG_WORD+4,1 if b%6==5 else 0)
  r.state.pc_sw=dsp.PERC_SW
  poke(r.state,G.BLOCKS,b+1);poke(r.state,P.TRIG_WORD,65536 if b%3==0 or b<4 else 0)
  poke(r.state,G.MARK0,0)
  counts.update(on=True,L1=0,L2=0,DDR=0);ticks=[]
  status,pc,count=fx.run(r,150000,fix,[dsp.PING_SW]);counts['on']=False
  assert status=='stop' and len(ticks)==2,(ty,status,pc,count,ticks)
  xfull=int(r.steps_n+ec.MEM_SCALE*(4*counts["L2"]+10*counts["DDR"]))
  cost=ticks[1]-ticks[0];stored=word(r.state,G.COST_PERC)
  assert cost>0 and not word(r.state,G.SKIPS),(ty,b,cost)
  pcm=struct.unpack('<32f',struct.pack('<32I',*(word(r.state,0x270000+4*k) for k in range(32))))
  assert all(map(math.isfinite,pcm))
  audio.extend(struct.pack("<32f",*pcm))
  result.append([cost,stored,max(map(abs,pcm)),xfull,counts['L2'],counts['DDR']])
 assert any(row[2] for row in result[:6]),ty
 row=dict(ty=ty,stats=result,peak=max(x[0] for x in result),pcm=hashlib.sha256(audio).hexdigest(),costs=[x[0] for x in result])
 print(json.dumps(row),flush=True)
for ty in map(int,sys.argv[1:]):test(ty)
undo()
