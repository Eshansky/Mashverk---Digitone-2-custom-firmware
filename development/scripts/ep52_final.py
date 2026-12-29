import ep49_test as ep,ana_test as a
import random,struct
from pathlib import Path
rng=random.Random(73)
old=a.sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw52/op4.bin').read_bytes())
new=a.sharcldr.LoadedMemory.from_stream(Path('../benchmarks/op4/op4.bin').read_bytes())
def render(m,q,v):
 a.mem=ep.mem=m
 x,states=ep.run(q,v,16,off=6,trigs=(0,10))
 return struct.pack('<512f',*x)
for j in range(16):
 q=[rng.randrange(128) for _ in range(16)] if j>3 else [127 if j>1 else 0]*16
 q[1]=j%2
 v=rng.randint(1,127)
 assert render(old,q,v)==render(new,q,v),j
 print(j,'OK',flush=True)
print('8192 samples identical')
