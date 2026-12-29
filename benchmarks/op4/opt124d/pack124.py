from build124 import *
from dnfw.osport.port import assemble as package
from dnfw import safety
from build94 import STOCK
data=img;previous=prev;here=p
expected=(here/'final7.bin').read_bytes()
updated=build()
assert updated==expected
assert updated==(here/'final7.bin').read_bytes()
cf=previous.find(3).unpack()
binary=package(STOCK.read_bytes(),cf,updated)
new=load(binary).container
assert new.find(7).unpack()==updated
for i in (2,3,4,5,8):assert new.find(i)==previous.find(i)
assert len(updated)<1048576
assert bs.walk(updated).entry_point==bs.walk(data).entry_point
def span(x,addr,count):return bs.read_span(x,D.dm_to_load(addr),count)
assert span(data,D.GRAN_STATE_DM+0x700,72)==span(updated,D.GRAN_STATE_DM+0x700,72)
from dnfw.perc import costs
assert bs.read_span(data,D.WORST_DDR+4*costs.MNM_BASE,72)==bs.read_span(updated,D.WORST_DDR+4*costs.MNM_BASE,72)
assert bytes.fromhex('0c8000055f006394') in cf
ok,report=safety.report(safety.preflight(load(STOCK.read_bytes()),binary))
print(report);assert ok
stage=here/'stage';stage.mkdir(exist_ok=True)
file=stage/'DN2-HW124-OS1.11.syx'
file.write_bytes(binary)
(stage/'SHA256SUMS').write_text(sha(binary)+'  '+file.name+'\n')
(here/'cf.bin').write_bytes(cf)
print('SHARC',sha(updated),'free',1048575-len(updated))
print('HW124',sha(binary),'sections 2,3,4,5,8 identical. CPU Guard and fixed weights identical.')
