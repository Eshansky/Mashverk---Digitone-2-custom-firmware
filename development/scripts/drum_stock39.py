"""Compare the packed drum pages to original 1.11 drawing callbacks."""
from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import drum_layout as dr
rec={0:238,2:264,4:264,8:256,9:264,13:264,14:304,15:72}
def cells():
 data=u.mem_read(c+32,1024)
 return {(i//8,i%8*8+j) for i,b in enumerate(data) if b for j in range(8) if b&(128>>j)}
for t in dr.types:
 init(t)
 count=0
 for page in [0,1]:
  for v in range(128):
   for j in rec:words[oid[j]]=v<<8
   actual=render()
   for j,r in rec.items():
    if j//8!=page:continue
    x=24+26*(j%4);y=8+(27 if j%8<4 else 0)
    u.mem_write(c+32,bytes(1024))
    fn=rd(0x4243325c+r*68+32)
    if j==0 and not 4<=v<=124:
     ref=max(4,min(124,v))
     call(fn,0,ref<<8,c,x,y,0)
     expected=set()
     for a,b in cells():
      if x<=a<x+19 and y+6<=b<y+11:
       a+=ref-v
       if not x<=a<x+19:continue
      expected.add((a,b))
    else:
     call(fn,0,v<<8,c,x,y,0)
     expected=cells()
    got={(a,b) for a,b in actual if x-2<=a<=x+20 and y<=b<y+17}
    assert got==expected and got,(t,j,v,sorted(got^expected)[:10])
    count+=1
 print(t,count,'stock comparisons OK',flush=True)
