"""Differential replay in SHARC, one entry point at a time."""
from pathlib import Path
import math,struct,hashlib,statistics,json
from dnfw.firmware.load import load
from dnfw.image import bootstream
from ana_test import dsp,sharcldr,sharc_run,h,fx,poke,word,live,M,P
import live77_dsp as z, lpg_dsp as F, diff54 as df
import random
def run(rev):
 data=load(Path(f'../builds/OP4-HW{rev}-candidate.syx').read_bytes()).container.find(7).unpack()
 mem=sharcldr.LoadedMemory.from_stream(data)
 r=sharc_run.Runner(mem,F.SW,regs={'M6':1,'M14':1,'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 st=r.state
 rng=random.Random(606)
 outputs={};counts={}
 def go(a,end):
  st.pc_sw=a
  status,pc,count=fx.run(r,125000,fx.Fixups(),[end])
  assert status=='stop' and pc==end,(status,pc,count)
  return count
 def fill(addr,n,b):
  for j in range(n):
   x=.45*math.sin(.093*(j+b*32))+.25*math.sin(.77*(j+b*32))
   poke(st,addr+j*4,live.bits(x))
 def record(key,addr,n,count):
  raw=struct.pack(f'<{n}I',*(word(st,addr+4*j) or 0 for j in range(n)))
  assert all(map(math.isfinite,struct.unpack(f'<{n}f',raw)))
  outputs.setdefault(key,bytearray()).extend(raw)
  counts.setdefault(key,[]).append(count)
 tr=15;ptr=0x270000
 poke(st,P.BUFFERS+4*tr,ptr)
 for b in range(240):
  h.mem.w.clear()
  ft=(7,6,7,6,7,0)[b//40]
  h._half(180+2*tr,ft)
  for s in range(65,81):h._half(M.frame_offset(s)+146*tr,rng.randrange(128)<<8)
  for a,v in h.mem.w.items():poke(st,a,v)
  poke(st,P.TRIG_WORD,(65536 if b%40==0 else 1 if b%40==32 else 0)<<tr)
  fill(ptr,32,b)
  record({6:'LPG',7:'PEQ',0:'bypass'}[ft],ptr,32,go(F.SW,z.FILTER))
 for i in range(16):poke(st,P.BUFFERS+4*i,ptr+128*i)
 for b in range(26):
  for i in range(16):poke(st,z.COLOUR+4*i,38 if b<12 else 90)
  poke(st,z.ACTIVE,1)
  fill(ptr,512,b)
  record('FILT16',ptr,512,go(z.FILTER,z.D.SMP_SW))
 # Find the restored stock instructions so the stop address tracks code size.
 blob=bootstream.read_span(data,z.BASE+2*(z.MAIN-z.CTRL),0x1200)
 off=blob.index(z.D.PVMIX_SITE_STOCK+df.jump(z.D.PVMIX_SITE_SW+9))
 for b in range(64):
  fill(z.MIX_BUF,64,b)
  poke(st,z.BRAKE,127 if b<46 else 0)
  record('BRK',z.MIX_BUF,64,go(z.D.PVMIX_SITE_SW,z.MAIN+off//2))
 for b in range(96):
  fill(0x80459130,64,b)
  poke(st,df.CTRL,127 if b<48 else 52)
  st.uregs[fx.UREG_CODES['R4']]=fx.Const(0x8005912c)
  record('DIFF',0x80459130,64,go(df.SW+len(df.objects()[0])//2,0xb83f75))
 return {k:[len(v)//4,hashlib.sha256(v).hexdigest(),round(statistics.mean(counts[k]),1)] for k,v in outputs.items()}
a,b=run('80'),run('81')
for k in a:
 assert a[k][:2]==b[k][:2],(k,a[k],b[k])
 print(json.dumps(dict(name=k,words=a[k][0],pcm=a[k][1],old=a[k][2],new=b[k][2])))
print('Effects PCM PASS')
