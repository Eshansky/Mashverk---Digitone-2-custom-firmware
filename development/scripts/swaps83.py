"""One SHARC voice. Cover all cold keys and all 90 ordered changes with held state."""
import synth_lab
from emu_cushion import R,m2,MEM_SCALE,clock_sites
from ana_test import h,Path,live,P,M,load,sharcldr,sharc_run,dsp,fx,poke,word,core,op4_image
from dnfw.perc import guard as G
from dnfw.image import bootstream
from patches82 import dense,names
import struct,math,csv,json,sys
assert __debug__
rev=87 if '--hw87' in sys.argv else 86 if '--hw86' in sys.argv else 85 if '--hw85' in sys.argv else 84 if '--hw84' in sys.argv else 83
out=Path(f'../builds/HW{rev}')
data=Path(f'../builds/OP4-HW{rev}-candidate.syx').read_bytes()
if rev==87:
 import hashlib,verify87
 assert hashlib.sha256(data).hexdigest()==verify87.SHA
if rev==86:
 import hashlib,verify86
 assert hashlib.sha256(data).hexdigest()==verify86.SHA
if rev==85:
 import hashlib,verify85
 assert hashlib.sha256(data).hexdigest()==verify85.SHA
if rev==84:
 import hashlib,verify84
 assert hashlib.sha256(data).hexdigest()==verify84.SHA
stream=load(data).container.find(7).unpack()
mem=sharcldr.LoadedMemory.from_stream(stream)
old=dsp.objects()['perc']
new=bootstream.read_span(stream,dsp.PERC_L2_LOAD,len(old))
codes={old[j-4:j] for pc,reg in clock_sites() if 4<=(j:=(pc-dsp.PERC_SW)*2)<len(old) and reg=='R8'}
sites=[dsp.PERC_SW+i//2+2 for i in range(0,len(new),2) if new[i:i+4] in codes]
assert len(sites)==2
counts,undo=R._count_memory()
expected=op4_image.guard_peaks()

def tick(r):
 x=int(r.steps_n+MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
 ticks.append(x)
 r.state.uregs[fx.UREG_CODES['R8']]=fx.Const(x)
def check(r):
 checks.append([m2.word_reg(r,'R'+str(k)) for k in (9,10)])
fix=fx.Fixups()
fix.hooks={pc:tick for pc in sites}
fix.hooks[0xbe10e3 if rev==87 else 0xbe10d2 if rev==86 else 0xbe10cb]=check
def new_voice():
 r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 for a,v in h.words.items():poke(r.state,a,v)
 for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:poke(r.state,a,v)
 return r
ticks=[];checks=[]
def play(r,ty,b):
 h.mem.w.clear()
 h.set_mnm(ty,[])
 h._half(2,60<<8);h._half(52,100<<8)
 for s,v in dense(ty,1,0).items():h._half(M.frame_offset(s),v)
 for k,v in h.mem.w.items():poke(r.state,k,v)
 r.state.pc_sw=dsp.PERC_SW
 poke(r.state,G.BLOCKS,b+1);poke(r.state,P.TRIG_WORD,65536);poke(r.state,P.TRIG_WORD+4,0)
 poke(r.state,G.MARK0,0)
 ticks.clear();checks.clear()
 counts.update(on=True,L1=0,L2=0,DDR=0)
 status,pc,count=fx.run(r,150000,fix,[dsp.PING_SW]);counts['on']=False
 assert status=='stop' and len(ticks)==2 and len(checks)==1,(ty,status,pc,count,ticks)
 assert not word(r.state,G.SKIPS)
 assert word(r.state,P.MNM_SCRATCH+P.GKEYS_OFF)==ty<<8
 pcm=struct.unpack('<32f',struct.pack('<32I',*(word(r.state,0x270000+4*k) for k in range(32))))
 assert all(map(math.isfinite,pcm))
 # This probe is just before the two MAX instructions.
 last,estimate=checks[0]
 if b<2:
  assert estimate==(expected[ty]*9//8 if rev>=85 else expected[ty]*5//4)+G.CHANGE_COST,(ty,estimate,b)
 return ticks[1]-ticks[0],max(last,estimate,G.PERC_IDLE_FLOOR),estimate

records=[]
for src in names:
 for dst in names:
  r=new_voice()
  first=play(r,src,0)
  if src==dst:
   prev=0;entry=first
  else:
   prev=src;entry=play(r,dst,1)
  repeat=play(r,dst,2)
  observed,predicted,initial=entry
  assert observed<=predicted,(prev,dst,entry)
  records.append([prev,dst,initial,predicted,observed,repeat[0],observed-repeat[0]])
 print('from',src,'ok',flush=True)
undo()
assert len(set((x[0],x[1]) for x in records))==100
with (out/'swaps.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['from_id_0_empty','to_id','seed_with_margin_and_change','forecast','actual','same_note_retrigger','difference'])
 w.writerows(records)
print('Cold starts 10 and changes 90 PASS. Maximum measured difference vs next retrigger',max(x[-1] for x in records))
