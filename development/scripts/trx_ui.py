from op4_coldfire import *
import json
from op4_trx import configure
configure()
from dnfw.perc import machines as pm
sy=json.loads(Path('../benchmarks/op4/hw37/symbols.json').read_text())
snd=kit+52
u.mem_write(snd+222,b'\x05')
call(sy['wr_names'])
assert len(pm.NAMES)==14
assert all(x.encode()+bytes(1) in b''.join(v for _,v in chunks) for x in pm.NAMES)
seq=0
for k in range(128):
 for direction in [-1,1]:
  seq+=1
  u.mem_write(snd+20+2*38,struct.pack('>H',k<<8))
  for name,z in [('op_event',seq),('smp_knob_d',direction*12),('smp_knob_code',8),('smp_knob_at',rd(0x4058E8D4))]:put(sy[name],z&0xffffffff)
  v=call(sy['smp_quant'],snd,38,32512 if direction>0 else 0,252)
  assert (v>>8)*34//128==max(0,min(13,min(13,k*34//128)+direction)),(k,direction,v)
  assert call(sy['smp_quant'],snd,38,k<<8,252)==min(52,k)<<8
print(pm.NAMES,'All 128 original TYPE codes, encoder H both directions OK')
