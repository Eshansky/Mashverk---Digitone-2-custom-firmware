"""Feed signed panel deltas into HW56, checking all 128 starting positions."""
from pathlib import Path
from snap55_ref import anchor
exec(Path('scripts/snap55_panel.py').read_text().split('event(17,1)')[0])
count=0
for t in (6,10):
 select(t)
 for j in ([9,17,25,33] if t==6 else [8]):
  for fixed in range(2 if t==6 else 1):
   if t==6:
    for m in (8,16,24,32):
     u.mem_write(snd+20+slots[m]*2,struct.pack('>H',op.raw(m,fixed if m==j-1 else 1-fixed)))
   for func in (0,1):
    event(17,func)
    for x in range(128):
     for d in (-127,-1,1,127):
      sign=1 if d>0 else -1
      y=turn(j,x<<8,d)
      v=anchor(x,sign,range(3,128,4)) if func and not fixed else max(0,min(127,x+sign))
      assert y==v<<8,(t,j,fixed,func,x,d,y,v)
      count+=1
   print(t,j,fixed,count,flush=True)
print('RATIO PASS',count)
