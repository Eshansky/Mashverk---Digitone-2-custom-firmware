"""Recreate the optimized SHARC render fragment, leave every other region intact."""
from patch import *
from dnfw.firmware.load import load
from dnfw.osport.port import assemble as package
from dnfw import safety
from build94 import STOCK
import struct
sha=lambda b:hashlib.sha256(b).hexdigest()
base=Path('../builds/HW121/DN2-HW121-OS1.11.syx').read_bytes()
assert __debug__ and sha(base)=='f8bd6a53949b7861af095b22f90f6b6f682d5fa5fa12af006e1c42b31f1979f8'
previous=load(base).container
assert previous.find(7).unpack()==data
updated=build()
assert updated==(here/'final7.bin').read_bytes()
cf=previous.find(3).unpack()
binary=package(STOCK.read_bytes(),cf,updated)
new=load(binary).container
assert new.find(7).unpack()==updated
for i in (2,3,4,5,8):assert new.find(i)==previous.find(i)
assert len(updated)==len(data) and len(updated)<1048576
assert bs.walk(updated).entry_point==bs.walk(data).entry_point
def span(x,addr,count):return bs.read_span(x,D.dm_to_load(addr),count)
assert span(data,D.GRAN_STATE_DM+0x700,72)==span(updated,D.GRAN_STATE_DM+0x700,72)
from dnfw.perc import costs
assert bs.read_span(data,D.WORST_DDR+4*costs.MNM_BASE,72)==bs.read_span(updated,D.WORST_DDR+4*costs.MNM_BASE,72)
assert bytes.fromhex('0c8000055f006394') in cf
ok,report=safety.report(safety.preflight(load(STOCK.read_bytes()),binary))
print(report);assert ok
stage=here/'stage';stage.mkdir(exist_ok=True)
file=stage/'DN2-HW122-OS1.11.syx'
file.write_bytes(binary)
(stage/'SHA256SUMS').write_text(sha(binary)+'  '+file.name+'\n')
(here/'cf.bin').write_bytes(cf)
print('SHARC',sha(updated),'free',1048575-len(updated))
print('HW122',sha(binary),'sections 2,3,4,5,8 identical. CPU Guard and fixed weights identical.')
