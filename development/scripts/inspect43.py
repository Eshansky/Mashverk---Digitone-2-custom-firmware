from op4_coldfire import *
import capstone as c
def dis(a,n):
 for i in c.Cs(c.CS_ARCH_M68K,c.CS_MODE_BIG_ENDIAN|c.CS_MODE_M68K_040).disasm(bytes(u.mem_read(a,n)),a):print('%08x'%i.address,i.bytes.hex(),i.mnemonic,i.op_str)
if __name__=='__main__':
 print(len(main),hex(rd(0x404f4420)))
 for tag,v in chunks:
  if tag==platform.area.CODE:
   x=platform.area.CodeChunk.unpack(v)
   if x.load<=0x404f4420<x.load+len(x.image):print(hex(x.load),len(x.image))
 dis(0x404f4400,70)
 dis(0x400645b0,70)
