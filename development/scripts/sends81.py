"""Replay 16 independently routed voices, alternating active PERF and drain."""
from pathlib import Path
import hashlib,struct,json,random
def test(rev):
 src=Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW'+rev)
 folder=Path('../benchmarks/op4/hw41' if rev=='81' else '../backups/pre-hw81')
 src=src.replace('../benchmarks/op4/hw41/env.json',str(folder/'env.json'))
 e={}
 exec(src,e)
 state=json.loads((folder/'symbols.json').read_text())['live77']
 frame=0x80005e60
 u=e['u'];put=e['put']
 rng=random.Random(801)
 def half(a,v):u.mem_write(a,struct.pack('>H',v))
 for i in range(16):
  key=e['kit']+52+1163*i
  put(0x800052a8+i*4,key)
  u.mem_write(key+222,b'\x07')
  put(0x80005308+i*4,i)
 result=bytearray()
 for b in range(640):
  if not b%40:
   on=b%160!=120
   put(state,1 if on else 0,65535 if b%80==0 else rng.randrange(65536))
   vals=[rng.randrange(-63,64),rng.randrange(-63,64),rng.randrange(128),rng.randrange(128)] if on else [0]*4
   put(state+20,*[v&0xffffffff for v in vals])
  for i in range(16):
   for j in (82,83,85,86,87,88,90):
    half(frame+168+i*146+2*j,rng.randrange(32513))
  e['call'](e['env']['env_tick'])
  for i in range(16):result.extend(u.mem_read(frame+168+i*146+164,18))
 print(rev,len(result),hashlib.sha256(result).hexdigest())
 return result
a,b=map(test,('80','81'))
assert len(set(a))>100 and a==b
print('640 PERF frames, masks, ramps, TAIL and exit identical PASS')
