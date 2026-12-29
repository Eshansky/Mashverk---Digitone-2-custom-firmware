from lab107 import *
import layout131 as lt
from types import SimpleNamespace
dr=SimpleNamespace(slots=[38,43],ids=[252,256])
src=(y.parent/'insert105/plock_next.py').read_text()
exec(src[src.index('assert (y/'):src.index('ids=[')])
for t in range(16):u.mem_write(snd(t)+222,bytes([19]))
for group in range(8):
 st=[0,15,63,127]
 clear(tab);use(tab)
 want={}
 for t in range(2*group,2*group+2):
  for j in st:
   want[t,j]={}
   for k in dr.slots:
    v=((j+7*t+k)%128)<<8
    assert write(t,j,k,v)==1 and read(t,j,k)==v,(t,j,k)
    want[t,j][k]=v
 clear(back);u.mem_write(tmp,bytes(26000));call(0x400de718,tmp,tab);call(0x400de51e,back,tmp);use(back)
 for t in range(16):
  for j in st+[1]:
   w=want.get((t,j),{})
   for k in dr.slots:assert read(t,j,k)==w.get(k,65535)
   assert dict(locklist(t,j))==w,(t,j,w,locklist(t,j))
   mirror=0x80003af0
   u.mem_write(mirror,bytes(16*202+128));call(0x400db092,t,lst,mirror)
   expected=bytearray(16*202+128)
   for k,v in w.items():struct.pack_into('>H',expected,34+202*t+k*2,v)
   assert dump(mirror,len(expected))==bytes(expected)
print('BUS native p-lock write, read, serialize, restore, list and apply. 8 runs x 2 tracks x 4 steps x 2 controls. Isolation PASS')
