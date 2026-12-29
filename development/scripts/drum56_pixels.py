"""Compare the packed screens against KICK at each encoder position."""
from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import drum_layout as dr
def cell(p,j):
 x=24+26*(j%4);y=8+27*(j%8<4)
 return frozenset((a-x,b-y) for a,b in p if x-2<=a<=x+20 and y<=b<y+17)
def set_drum(ty):
 global t,oid,words
 t=ty
 u.mem_write(kit+52+222,bytes([ty]));call(sy['wr_names'])
 oid=dr.ids
 raw=dr.kickraw if ty==14 else dr.raw
 words={id:raw(j,dr.defaults[dr.types.index(ty)][j]) for j,id in enumerate(oid)}
pairs={0:0,2:3,3:2,4:13,5:9,6:9,8:11,9:10,13:10,15:15}
ref={};n=0
for ty in (14,5,11,12):
 set_drum(ty)
 if ty==12:pairs.update({12:9,13:9,14:2})
 for page in [0,1]:
  indices=[j for j in (set(pairs.values()) if ty==14 else pairs) if j//8==page]
  for v in range(128):
   for j in indices:words[oid[j]]=v<<8
   frame=render()
   for j in indices:
    actual=cell(frame,j)
    if ty==14:
     if j==15:
      # LEV keeps its native AMP meter. BODY now has a sprite.
      u.mem_write(c+32,bytes(1024))
      call(0x400c08fc,0,v<<8,c,102,8,0)
      data=u.mem_read(c+32,1024)
      actual=cell({(i//8,i%8*8+b) for i,a in enumerate(data) if a for b in range(8) if a&(128>>b)},15)
     ref[j,v]=actual
    else:
     assert actual==ref[pairs[j],v],(ty,j,v,actual^ref[pairs[j],v])
     n+=1
 print(ty,n,flush=True)
print('KICK pixels PASS',n)
