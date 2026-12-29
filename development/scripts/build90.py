"""Build the SHARC section; preserve the verified HW89 ColdFire payload verbatim."""
from pathlib import Path
import hashlib
from dnfw.firmware.load import load
from dnfw.osport.port import assemble
from op4_dsp import build,out
from verify89 import SHA as base_sha
stock=Path('../firmware/Digitone_II_OS1.11.syx').read_bytes()
base=Path('../builds/HW89/DN2-HW89-OS1.11.syx').read_bytes()
assert hashlib.sha256(base).hexdigest()==base_sha
cf=load(base).container.find(3).unpack()
stream=build(load(stock).container.find(7).unpack())
data=assemble(stock,cf,stream)
fw=load(data).container
assert fw.find(7).unpack()==stream and fw.find(3).unpack()==cf
(out/'op4.bin').write_bytes(stream)
Path('../builds/OP4-HW90-candidate.syx').write_bytes(data)
print(len(data),hashlib.sha256(data).hexdigest())
