"""Replay both DSP images through envelope changes within a note and at release."""
from ana_test import *
import cz17_layout as z, random
from dnfw.perc import guard as G
def render(rev):
 image=load(Path(f'../builds/OP4-HW{rev}-candidate.syx').read_bytes()).container.find(7).unpack()
 r=sharc_run.Runner(sharcldr.LoadedMemory.from_stream(image),dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 st=r.state
 for a,v in h.words.items():poke(st,a,v)
 for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(96.)),(P.BUFFERS,0x270000)]:poke(st,a,v)
 rng=random.Random(819)
 pcm=bytearray()
 for b in range(168):
  h.mem.w.clear()
  h.set_mnm(9,[]);h._half(2,96<<8);h._half(52,100<<8)
  note,age=divmod(b,8)
  v=z.defaults[:]
  v[0:4]=[b%33,(b*7+1)%33,note%4,note%3]
  v[7]=rng.randrange(128)
  v[14:16]=[note%7,6-note%7]
  for i in (0,1):
   for j in z.env(i):
    v[j]=99 if note%2 else rng.randrange(85,100)
    v[j+4]=0 if note%3==0 else rng.randrange(100)
  for j,x in enumerate(v):h._half(M.frame_offset(z.slots[j]),z.raw(j,x))
  for a,x in h.mem.w.items():poke(st,a,x)
  st.pc_sw=dsp.PERC_SW
  poke(st,G.BLOCKS,b+1);poke(st,P.TRIG_WORD,65536 if age==0 else 0);poke(st,P.TRIG_WORD+4,1 if age==5 else 0)
  poke(st,G.MARK0,0)
  status,pc,count=fx.run(r,150000,fx.Fixups(),[dsp.PING_SW])
  assert status=='stop',(b,pc,status)
  raw=struct.pack('<32I',*(word(st,0x270000+4*k) or 0 for k in range(32)))
  assert all(map(math.isfinite,struct.unpack('<32f',raw)))
  pcm.extend(raw)
 assert any(pcm)
 print(rev,len(pcm)//4,hashlib.sha256(pcm).hexdigest(),flush=True)
 return pcm
a,b=map(render,('80','81'))
assert a==b,next(i//128 for i,(l,r) in enumerate(zip(a,b)) if l!=r)
print('CZ 168 blocks including sustain, gate off, phase wraps, automation PASS')
