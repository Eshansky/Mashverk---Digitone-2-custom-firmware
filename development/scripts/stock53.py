from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import drum_layout as dr
t=14
u.mem_write(kit+52+222,bytes([14]));call(sy['wr_names']);oid=dr.ids;words={id:dr.kickraw(j,dr.defaults[4][j]) for j,id in enumerate(oid)}
for page,targets in enumerate([{2:265,5:279},{9:254,11:256,12:265}]):
 for v in range(128):
  for j in targets:words[oid[j]]=v<<8
  actual=render()
  for j,r in targets.items():
   x=24+26*(j%4);y=8+27*(j%8<4)
   u.mem_write(c+32,bytes(1024))
   fn=rd(0x4243325c+r*68+32)
   call(fn,0,((v*126+63)//127 if j==5 else v)<<8,c,x,y,0)
   data=u.mem_read(c+32,1024)
   expected={(i//8,i%8*8+b) for i,a in enumerate(data) if a for b in range(8) if a&(128>>b)}
   got={(a,b) for a,b in actual if x-2<=a<=x+20 and y<=b<y+17}
   assert expected and got==expected,(j,v,got^expected)
print('640 stock widget comparisons PASS')
