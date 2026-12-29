"""Check the complete decoded HW113a builds against the released HW113 and independent design B rasters."""
from pathlib import Path
from dnfw.mods import platform
from dnfw.firmware.load import load
from hashlib import sha256
import json,struct
p=Path(__file__).resolve().parent
src=p.parent/'icons113'
base=Path('../builds/HW113/DN2-HW113-OS1.11.syx').read_bytes()
candidate=(p/'stage/DN2-HW113a-OS1.11.syx').read_bytes()
assert sha256(base).hexdigest()=='505028b14ddd8a9b536555754046876691fbdb852fa753c30d05df53f4627c16'
assert sha256(candidate).hexdigest()==(p/'stage/SHA256SUMS').read_text().split()[0]
print('HW113a',sha256(candidate).hexdigest())
a,b=[load(raw).container for raw in (base,candidate)]
for k in (2,4,5,7,8):assert a.find(k)==b.find(k)
print('HW113 bootstrap, updater, metadata, outbox and SHARC bit-identical PASS')
cf=a.find(3).unpack();cf2=b.find(3).unpack()
assert len(cf)==len(cf2)
assert cf==(src/'cf/cf.bin').read_bytes() and cf2==(p/'cf/cf.bin').read_bytes()
for name in ('cf/hw41/symbols.json','cf/hw41/env.json','twin.bin','cf/op4.bin','artwork.inc'):
 assert (p/name).read_bytes()==(src/name).read_bytes(),name
sym=json.loads((p/'cf/hw41/symbols.json').read_text())
screens=json.loads((p.parents[2]/'design/MachineSel/screens.json').read_text())
def raster(name,version):
 frame=bytes.fromhex(screens['data'][screens['keys'].index(name)][version])
 # Clip columns 8..41 from display rows 16..37 into left-aligned, padded 64-bit rows.
 return b''.join((int.from_bytes(frame[16*y+1:16*y+6],'big')>>6<<30).to_bytes(8,'big') for y in range(16,38))
main,blocks=platform.split(cf)
main2,blocks2=platform.split(cf2)
assert main==main2 and len(blocks)==len(blocks2)==9
edited=0
for i,(a0,a1) in enumerate(blocks):
 obj=platform.area.CodeChunk.unpack(a1)
 if obj.load!=0x46ac0000:
  assert blocks[i]==blocks2[i]
  continue
 data=bytearray(obj.image)
 for idx,name in [(4,'CZ'),(5,'WEST')]:
  ofs=sym['msi_bits']-obj.load+176*idx
  old=raster(name,1);new=raster(name,2)
  assert len(old)==len(new)==176 and data[ofs:ofs+176]==old and old!=new
  data[ofs:ofs+176]=new
  edited+=1
  print(name,'approved A -> B',sum(a!=b for a,b in zip(old,new)),'bytes changed, same range and stride')
 blocks[i]=(a0,platform.area.CodeChunk(obj.load,bytes(data),obj.bss).pack())
assert edited==2
assert platform.join(main,blocks)==cf2
print('Whole ColdFire image equals HW113 after replacing exactly the CZ PHASE and WEST bitmaps. Code, relocations, boot entrypoints, FX, other icons and TWIN unchanged PASS')
