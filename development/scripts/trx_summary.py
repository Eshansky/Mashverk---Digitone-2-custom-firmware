from pathlib import Path
import hashlib
from dnfw.firmware.load import load
from dnfw.image import bootstream as B
from dnfw.mods import platform
from dnfw.waverider import dsp as D
from dnfw.perc.costs import HEAVIEST
from dnfw.md.machines import ORDER
import struct
logs=Path('../benchmarks/op4')
builds=Path('../builds')
ref=None
for name,fn,folder in [('HW13',builds/'HW13/DN2-WAVE-HW13-OS1.11.syx','hw13'),('HW14',builds/'OP4-HW14-candidate.syx','hw14'),('HW14CF',logs/'hw14cf/experiment.syx','hw14cf')]:
 data=fn.read_bytes()
 assert hashlib.sha256(data).hexdigest()==(logs/folder/'hw_gate.log').read_text().split()[-1]
 fw=load(data).container
 b=fw.find(7).unpack()
 print(name,'SYX',len(data),'SHARC',len(b),'free',1048575-len(b))
 tests={}
 for k in range(3):
  for row in (logs/'hw14'/(name+str(k)+'.log')).read_text().splitlines():
   v,m,d,n=row.split()
   assert v==name
   tests[m]=d
 assert set(tests)==set(ORDER[:14])
 if ref is None:ref=tests;continue
 assert tests==ref
 cost=struct.unpack('<128I',B.read_span(b,D.WORST_DDR,512))
 assert all(cost[i]==HEAVIEST[ORDER[min(i*34//128,13)]] for i in range(128))
 assert not any(x.target==D.MD_DELAY_DDR for x in B.walk(b).blocks)
 _,chunks=platform.split(fw.find(3).unpack())
 cf={c.load:c.image for tag,payload in chunks if tag==platform.area.CODE for c in [platform.area.CodeChunk.unpack(payload)]}
 assert all(not any(n.encode()+bytes(1) in block for block in cf.values()) for n in ORDER[14:])
 if name=='HW14':
  tables=B.read_span(b,0x82030000,28616)
  assert 0x47000000 not in cf
 else:
  assert cf[0x47000000][:28616]==tables
  assert tables not in b
 print('TRX match x14, no PI delay, no removed types, all 128 guard costs match.')
