from pathlib import Path
from dnfw.firmware.load import load
from dnfw.osport.port import assemble
import hashlib
old=load(Path('../builds/HW50/DN2-HW50-OS1.11.syx').read_bytes())
assert old.container.find(7).unpack()==Path('../backups/pre-hw51/op4.bin').read_bytes()
cf=old.container.find(3).unpack()
sharc=Path('../benchmarks/op4/op4.bin').read_bytes()
data=assemble(Path('../firmware/cache/dn2.syx').read_bytes(),cf,sharc)
for i,section in [(3,cf),(7,sharc)]:assert load(data).container.find(i).unpack()==section
print(len(data),hashlib.sha256(data).hexdigest())
Path('../builds/OP4-HW51-candidate.syx').write_bytes(data)
