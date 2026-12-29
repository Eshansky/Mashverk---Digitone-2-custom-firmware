from live105 import *
import layout131 as lt
from types import SimpleNamespace
dr=SimpleNamespace(slots=lt.slots[:2],ids=lt.ids[:2])
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
def vs(t):
 p=snd(t)
 return u.mem_read(p+222,1),[r16(p+20+2*s) for s in (*dr.slots,33,34,35,37,38)],row(p)
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob);assert savekit()==(X/f'control{n}.bin').read_bytes()
 for t in range(16):
  p=snd(t);u.mem_write(p+222,bytes([19]))
  for j,s in enumerate(dr.slots):half(p+20+2*s,(((t*9+3*j+27*n)&127)<<8)+int(not j)*53)
  half(p+94,0x3947);half(p+96,((11*t+n)&127)<<8)
  a=(t*77+n)&255;b=(n*117+t*33)&255
  u.mem_write(p+86,bytes([71,66,33,a,(a+17*b+53)&127,b]))
  call(env['select97'],p,0,8)
  for j in range(8):
   val(t,120+j,(15*t+7*j+n)%128)
   assert call(env['id105'],p,120+j)==402+j
 a=list(map(vs,range(16)))
 data=savekit();loadkit(blob);loadkit(data)
 for t,b in enumerate(a):
  c=vs(t)
  assert b[:2]==c[:2],(t,b,c)
  assert all((b[2][k]&127)==(c[2][k]&127) for k in range(8,16)) and c[2][13]&0xff80==0x5200,(b,c)
print('PASS 160 voices BUS GROUP with COMP, 10 legacy kits')
