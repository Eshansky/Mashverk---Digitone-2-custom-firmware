"""Compare actual per-voice gain words from the HW72 and HW73 control routines."""
from pathlib import Path
import struct,hashlib
from random import Random
src=Path('scripts/op4_coldfire.py').read_text()
def run(source):
 e={}
 exec(source,e)
 u=e['u']; call=e['call']; env=e['env']; kit=e['kit']
 rand=Random(71)
 frame=0x80005e60
 def half(a,v):u.mem_write(a,struct.pack('>H',v))
 for i in range(16):
  key=kit+52+1163*i
  e['put'](0x800052a8+i*4,key)
  u.mem_write(key+222,b'\7')
  vals=[i%8,i+1,rand.randrange(128),rand.randrange(128),[0,31,63,127][i%4],0,i//8,127-i*5]
  lane=[v<<8 for v in vals]+[rand.getrandbits(16) for _ in range(4)]
  for k,v in enumerate(lane,8):call(env['ext_set'],key,k,v)
 output=bytearray()
 for n in range(3600):
  if n%900==0:half(frame+216,[80,125,190,300][n//900]*120)
  half(frame+34,65535 if not n else (rand.getrandbits(16) if n%203==0 else 0))
  for i in range(16):half(frame+348+i*146,32767)
  call(env['env_tick'])
  output.extend(b''.join(u.mem_read(frame+348+146*i,2) for i in range(16)))
 return output
prior=src.replace('OP4-HW73-candidate.syx','HW72/DN2-HW72-OS1.11.syx').replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw73/hw41/env.json')
a=run(prior)
b=run(src)
assert len(set(a))>100 and a==b
print(hashlib.sha256(b).hexdigest())
print('HW72 and HW73, 57600 voice gain words identical PASS')
