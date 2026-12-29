from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import random
rng=random.Random(25)
count=0
for t,n in enumerate([6,3,4,5,2,2],6):
 init(t)
 top=[op.tops+[9]*4+[127]*4,[127]*16+[3]+[127]*5,ch.top,cz.top,an.top,sc.top][t-6]
 for step in range(12):
  vals=[0 if step==0 else x if step==1 else rng.randrange(x+1) for x in top]
  words={oid[j]:raw(j,q) for j,q in enumerate(vals)}
  for page in range(n):
   for i in [0,1+step%8]:
    put(sy['smp_knob_code'],i);put(sy['smp_knob_at'],rd(0x4058e8d4))
    p=render()
    count+=1
 print(t,count,flush=True)
print('Limit and random frames OK:',count)
