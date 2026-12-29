from live105 import *
import layout131 as lt
from types import SimpleNamespace
dr=SimpleNamespace(slots=lt.slots[:2],ids=lt.ids[:2])
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
def vs(t):
 p=snd(t)
 return u.mem_read(p+222,1),[r16(p+20+2*s) for s in dr.slots],row(p)
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob);assert savekit()==(X/f'control{n}.bin').read_bytes()
 for t in range(16):
  p=snd(t);u.mem_write(p+222,bytes([19]))
  for j,s in enumerate(dr.slots):half(p+20+2*s,(((t*9+3*j+27*n)&127)<<8)+int(not j)*53)
  call(env['select97'],p,0,4)
  for j in range(8):
   val(t,120+j,(15*t+7*j+n)%128)
   assert call(env['id105'],p,120+j)==369+j
 a=list(map(vs,range(16)))
 data=savekit();loadkit(blob);loadkit(data)
 for t,b in enumerate(a):
  c=vs(t)
  assert b[:2]==c[:2],(t,b,c)
  assert all((b[2][k]&127)==(c[2][k]&127) for k in range(8,16)) and c[2][13]&0xf000==0x5000,(b,c)
print('PASS 160 voices BUS with Disperser, 10 legacy kits')
