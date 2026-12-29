"""HW50/HW51 binary PCM and voice table equality, including re-use and eviction."""
import wave_test as w
from pathlib import Path
import math,random,struct
from op4_native import dsp
rng=random.Random(510)
old=w.sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw53/op4.bin').read_bytes())
new=w.mem
changes=[]
for j in range(128):
 v=w.w.defaults.copy()
 for i in range(22):v[i]=rng.randrange(128)
 v[0]=(j*53)%128
 v[6]=[64,0,127,64,32][j%5]
 v[16]=j%4
 v[8]=[64,1,92,113,127][j%5]
 changes.append(v)
for shift in (0,64,127):
 a=w.w.defaults.copy();a[6]=shift
 b=a.copy();b[3]=0
 for v in [a,b,a,b,b,a]:changes.append(v)
def run(mem):
 w.mem=mem
 tables=[]
 def capture(s):
  def bits(a,n):return struct.pack('<%dI'%n,*(w.word(s,a+4*i) or 0 for i in range(n)))
  tables.append(bits(dsp.MNM_RENDER_DM+512+13*4,32))
  if w.word(s,dsp.MNM_RENDER_DM+24*4):tables.append(bits(dsp.PI_SCRATCH_DM,32))
 x,steps=w.play(mem,changes[0],n=len(changes),changes=changes,trigs=tuple(range(0,len(changes),7)),capture=capture)
 assert max(map(abs,x))>0 and all(map(math.isfinite,x))
 print(len(x),sum(steps),max(steps),flush=True)
 return struct.pack('<%df'%len(x),*x),tables
x,t=run(old);y,u=run(new)
assert x==y and t==u
print(len(x)//4,'PCM samples and',len(t),'tables identical')
