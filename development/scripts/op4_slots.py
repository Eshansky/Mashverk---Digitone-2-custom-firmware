from op4_probe import *
from collections import defaultdict
rows=defaultdict(list)
for i in range(285):
 o=0x401f7f94+60*i-cf.BASE
 r=struct.unpack_from('>15I',b,o)
 if i==238: print([hex(w) for w in r])
 k=r[1]
 if 25<=k<=64 and i>=145:
  f=r[12]-cf.BASE;txt=b[f:f+10].split(b'\0')[0]
  rows[k].append((i,txt.decode(errors="ignore"),hex(r[9])))
for k in range(25,65): print(k,*rows[k])
