from dnfw.mods import platform
from dnfw.firmware.load import load
from pathlib import Path
import capstone as ca,struct
b=platform.split(load(Path('../firmware/cache/dn2.syx').read_bytes()).container.find(3).unpack())[0]
base=0x40000400
md=ca.Cs(ca.CS_ARCH_M68K,ca.CS_MODE_BIG_ENDIAN|ca.CS_MODE_M68K_040)
def dump(a,n):
 for i in md.disasm(b[a-base:a-base+n],a):print('%x'%i.address,i.bytes.hex(),i.mnemonic,i.op_str)
def find(h):
 k=-1
 while True:
  k=b.find(bytes.fromhex(h),k+1)
  if k==-1:break
  yield k+base
