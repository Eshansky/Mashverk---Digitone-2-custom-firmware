import emu_boot_check as b
from pathlib import Path
from dnfw.firmware.load import load
import sys
b.SYX=Path('../firmware/cache/dn2.syx').resolve()
stock=load(b.SYX.read_bytes()).container.find(3).unpack()
at=b.found(b.symbols.resolve(stock).panel_diff,stock)
candidate=Path('../builds/OP4-HW92-candidate.syx')
name=sys.argv[1]
if name=='hw94packed':
 from build94 import CANDIDATE as candidate
if name=='hw93packed':
 from build93 import CANDIDATE as candidate
image=Path('../benchmarks/op4/hw41/'+name+'.bin')
image.write_bytes(stock if name=='stock' else load(candidate.read_bytes()).container.find(3).unpack())
result=b.run(image,450_000_000,at)
print(name,result)
assert result[1] and not result[2]
