"""Compare old files saved with HW69 and reload each in HW74."""
from pathlib import Path
src=Path('scripts/op4_coldfire.py').read_text()
a={};b={}
exec(src.replace('OP4-HW74-candidate.syx','HW69a/DN2-HW69a-OS1.11.syx').replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw70/hw41/env.json'),a)
exec(src,b)
def read(e,addr,n):
 return [e['call'](e['env']['ext_get'],addr,j)&65535 for j in range(n)]
for n in range(5):
 image=Path('../builds/HW69/checks/pulse-kit%d.bin'%n).read_bytes()
 for e in [a,b]:
  e['u'].mem_write(0x80030000,image)
  e['call'](0x400ddc52,e['kit'],0x80030000)
 for i in range(16):
  addr=b['kit']+52+i*1163
  v=read(a,addr,16);w=read(b,addr,20)
  assert v[:12]==w[:12] and v[14:16]==w[14:16] and w[12]==32512
  for k in range(16):
   lvl=(v[12+(k//8)]>>(2*(k%8)))&3
   assert ((w[16+(k//4)]>>(4*(k%4)))&15)==[7,10,12,15][lvl]
 print('Legacy kit',n,'OK')
print('80 old tracks, MOD and all 1280 Pulse steps PASS')
