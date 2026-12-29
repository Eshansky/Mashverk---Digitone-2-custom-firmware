from bus144 import *
from op4_native import assemble
import re
s=(p.parent/'opt124d/op124.asm').read_text()
s=re.sub(r'JUMP 0x[0-9a-f]+;( +// -> wr_test122_)',r'JUMP 0x0;\1',s)
start=0xbe7651;end=0xbe849d;size=2*(end-start)
def compile145(s):
 src,raw,ofs=assemble(s,start)
 assert ofs[-1]<=size
 return raw[:ofs[-1]].ljust(size,b'\0')
at=D.l2_sw_to_load(start)
before=bs.read_span(base,at,size)
check=compile145(s)
print('equal',check==before,len(before),sum(a!=b for a,b in zip(check,before)),[(k,x,y)for k,(x,y) in enumerate(zip(check,before)) if x!=y][:22])
assert check==before
