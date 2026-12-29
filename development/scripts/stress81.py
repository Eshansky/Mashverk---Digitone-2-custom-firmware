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
folder=Path('../builds/HW81/checks')
rev=sys.argv[1]
assert rev in ('80','81')
initial=json.loads(Path('../builds/HW74/checks/initial.json').read_text())
image=load(Path('../builds/'+('HW74/DN2-HW74-OS1.11.syx' if rev=='74' else f'OP4-HW{rev}-candidate.syx')).read_bytes()).container.find(7).unpack()
print('DSP',hashlib.sha256(image).hexdigest(),flush=True)
mem=sharcldr.LoadedMemory.from_stream(image)
old=dsp.objects()['perc'];new=bootstream.read_span(image,dsp.PERC_L2_LOAD,len(old))
ops={old[j-4:j] for pc,reg in ec.clock_sites() if 4<=(j:=(pc-dsp.PERC_SW)*2)<len(old) and reg=='R8'}
sites=[dsp.PERC_SW+i//2+2 for i in range(0,len(new),2) if new[i:i+4] in ops]
assert len(sites)==2
import drum_layout as dr
counts,undo=ec.R._count_memory()
def test(ty):
 rng=Random(7500+ty)
 def controls(move):
  h.mem.w.clear()
  h.set_mnm(ty,[])
  h._half(2,60<<8)
  h._half(52,100<<8)
  if not move:
   for s,x in initial[str(ty)].items():h._half(M.frame_offset(int(s)),x)
  elif ty in dr.types:
   limits=[127]*16
   limits[8 if ty==14 else 1]=1 if ty==13 else 3
   scale={13:dr.epraw,14:dr.kickraw}.get(ty,dr.raw)
   for j,s in enumerate(dr.slots):h._half(M.frame_offset(s),scale(j,rng.randint(0,limits[j])))
  elif ty==6:
   v=[rng.randint(0,n) for n in tops+[9]*4+[127]*4]
   for j,(s,*_) in enumerate(params):h._half(M.frame_offset(s),packed(j,v))
  else:
   w={7:wave_layout,8:chip_layout,9:cz17_layout,10:west_layout}[ty]
   top=w.top if ty!=7 else [3 if j==16 else 127 for j in range(22)]
   for j,limit in enumerate(top):h._half(M.frame_offset(w.slots[j]),w.raw(j,rng.randint(0,limit)))
 controls(False)
 r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 for a,v in (h.words|h.mem.w).items():poke(r.state,a,v)
 for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,v)
 result=[];audio=bytearray()
 def clock(r):
  x=int(r.steps_n+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
  ticks.append(x);r.state.uregs[fx.UREG_CODES['R8']]=fx.Const(x)
 fix=fx.Fixups();fix.hooks={pc:clock for pc in sites}
 for b in range(40):
  if 6<=b<36:
   controls(True)
   for a,v in h.mem.w.items():poke(r.state,a,v)
  if b==36:
   controls(False)
   for a,v in h.mem.w.items():poke(r.state,a,v)
  r.state.pc_sw=dsp.PERC_SW
  poke(r.state,G.BLOCKS,b+1);poke(r.state,P.TRIG_WORD,65536 if b in (0,5,6,9,11,13,16,19,23,26,30,33,36) else 0)
  poke(r.state,G.MARK0,0)
  counts.update(on=True,L1=0,L2=0,DDR=0);ticks=[]
  status,pc,count=fx.run(r,150000,fix,[dsp.PING_SW]);counts['on']=False
  assert status=='stop' and len(ticks)==2,(ty,status,pc,count,ticks)
  xfull=int(r.steps_n+ec.MEM_SCALE*(4*counts["L2"]+10*counts["DDR"]))
  cost=ticks[1]-ticks[0];stored=word(r.state,G.COST_PERC)
  assert b==0 or b>=6 or abs(cost-stored)<=1,(ty,b,cost,stored)
  pcm=struct.unpack('<32f',struct.pack('<32I',*(word(r.state,0x270000+4*k) for k in range(32))))
  assert all(map(math.isfinite,pcm))
  audio.extend(struct.pack("<32f",*pcm))
  result.append([cost,stored,max(map(abs,pcm)),xfull,counts['L2'],counts['DDR']])
 assert any(row[2] for row in result[:6]),ty
 row=dict(ty=ty,stats=result,peak=max(x[0] for x in result),pcm=hashlib.sha256(audio).hexdigest(),costs=[x[0] for x in result])
 print(json.dumps(row),flush=True)
for ty in map(int,sys.argv[2:]):test(ty)
undo()
