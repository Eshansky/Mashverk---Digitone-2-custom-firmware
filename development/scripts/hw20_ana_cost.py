"""Instrument the two EMUCLK reads around an isolated HW19/20 ANA render. No firmware edits."""
import synth_lab
import emu_cushion as ec
from ana_test import *
from dnfw.perc import guard as G
from dnfw.md import machines as mm
import wave_layout,chip_layout,cz17_layout,ana_layout,sys
from dnfw.image import bootstream
from op4_dsp import patch
from op4_layout import tops
from random import Random
import runpy
rev=int(sys.argv[1])
if rev==19:
 ana_layout=type('Old',(),{k:v for k,v in runpy.run_path('../backups/pre-hw20/ana_layout.py').items() if not k.startswith('_')})
 ana_layout.defaults[0]=1
image=load(next(Path('../builds/HW'+str(rev)).glob('*.syx')).read_bytes()).container.find(7).unpack()
mem=sharcldr.LoadedMemory.from_stream(image)
old=dsp.objects()['perc'];new=bootstream.read_span(image,dsp.PERC_L2_LOAD,len(old))
ops={old[j-4:j] for pc,reg in ec.clock_sites() if 4<=(j:=(pc-dsp.PERC_SW)*2)<len(old) and reg=='R8'}
sites=[dsp.PERC_SW+i//2+2 for i in range(0,len(new),2) if new[i:i+4] in ops]
assert len(sites)==2
layouts=[None,wave_layout,chip_layout,cz17_layout,ana_layout]
names=['OP-4','WAVE','CHIP','CZ','ANA',*mm.NAMES[:14]]
counts,undo=ec.R._count_memory()
def test(t):
 name=names[t];rng=Random(1800+t)
 def controls(move):
  h.mem.w.clear()
  if t>=5:
   h.set_controls(t-5,[rng.random() for _ in range(8)] if move else live.defaults(name))
   h.mem.put(M.FRAME+148,5)
  else:
   h.set_mnm(6+t,[])
   if t==0:
    v=list(patch[:48]) if not move else [rng.randint(0,n) for n in tops+[9]*4+[127]*4]
    for j,(s,*_) in enumerate(params):h._half(M.frame_offset(s),packed(j,v))
   else:
    w=layouts[t]
    top=w.top if t!=1 else [{16:3,23:1,24:3}.get(j,127) for j in range(32)]
    for j,s in enumerate(w.slots):h._half(M.frame_offset(s),w.raw(j,rng.randint(0,top[j]) if move else w.defaults[j]))
  h._half(2,60<<8)
 controls(False)
 r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 for a,v in (h.words|h.mem.w).items():poke(r.state,a,v)
 for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,v)
 result=[]
 def clock(r):
  x=int(r.steps_n+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
  ticks.append(x);r.state.uregs[fx.UREG_CODES['R8']]=fx.Const(x)
 fix=fx.Fixups();fix.hooks={pc:clock for pc in sites}
 for b in range(23):
  if b==6:
   ana_layout.defaults[ana_layout.labels.index("CHOR")]=1
   controls(False)
   for a,v in h.mem.w.items():poke(r.state,a,v)
  if b>=21:
   controls(True)
   for a,v in h.mem.w.items():poke(r.state,a,v)
  if b==12:
   controls(False)
   for a,v in h.mem.w.items():poke(r.state,a,v)
  r.state.pc_sw=dsp.PERC_SW
  poke(r.state,G.BLOCKS,b+1);poke(r.state,P.TRIG_WORD,65536 if b in ((0,) if t==4 else (0,5,6,9,11)) else 0)
  poke(r.state,G.MARK0,0)
  counts.update(on=True,L1=0,L2=0,DDR=0);ticks=[]
  status,pc,count=fx.run(r,150000,fix,[dsp.PING_SW]);counts['on']=False
  assert status=='stop' and len(ticks)==2,(name,status,pc,count,ticks)
  cost=ticks[1]-ticks[0];stored=word(r.state,G.COST_PERC)
  assert b==0 or b>=6 or abs(cost-stored)<=1,(name,b,cost,stored)
  pcm=struct.unpack('<32f',struct.pack('<32I',*(word(r.state,0x270000+4*k) for k in range(32))))
  assert all(map(math.isfinite,pcm))
  result.append([cost,stored,max(map(abs,pcm))])
 assert any(row[2] for row in result[:6]),name
 print(json.dumps([name,result]),flush=True)
test(4)
undo()
