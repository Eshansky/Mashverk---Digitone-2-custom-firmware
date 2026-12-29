from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import drum_layout as dr, popup62
t=12;init(t)
def check_names(k):
 for j,expected in [(12,'RAND'),(13,dr.metal_f[k]),(14,'INHM')]:
  for off in [40,48]:
   full=popup62.metal[k] if j==13 else popup62.drums[dr.types.index(t)][j]
   addr=rd(0x468fffcc+dr.ids[j]*60+off)
   val=bytes(u.mem_read(addr,24)).split(b'\0')[0].decode()
   assert val==(full if off==40 else expected),(j,k,val,expected)
frames=[]
for k in range(4):
 u.mem_write(kit+52+20+2*dr.slots[1],dr.raw(1,k).to_bytes(2,'big'))
 words[oid[1]]=dr.raw(1,k)
 call(sy['wr_names']);check_names(k)
 for page in [0,1]:
  default=render()
  if page or not k:frames.append(default)
  for i in range(8):
   locked=[oid[page*8+i]];q=render();locked=[]
   x=33+26*(i%4);y=27 if i<4 else 0
   assert q^default=={(x+dx,y+dy) for dx in range(-11,12) for dy in range(26)},(k,page,i)
# When editing a TYPE lock, SYN2 follows the step, MOD follows the kit.
page=1
for k in range(4):
 words[oid[1]]=dr.raw(1,k);locked=[oid[1]]
 assert render()==frames[k+1]
 check_names(3)
locked=[]
assert len(set(frozenset(frame) for frame in frames[1:]))==4
assert all(abs(x-59)<=11 and 0<=y<=6 for frame in frames[1:] for x,y in frame^frames[1])
png('METAL',frames,1,4)
print('4 names, TYPE override, 64 lock masks PASS')
