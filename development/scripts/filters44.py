from pathlib import Path
import sys
n=int(sys.argv[1])
if n==43:
 import types
 mod=types.ModuleType('op4_coldfire')
 exec(Path('scripts/op4_coldfire.py').read_text().replace('HW44','HW43'),mod.__dict__)
 sys.modules['op4_coldfire']=mod
# Filter page does not require the SYN label initializer (different addresses per build).
src=Path('scripts/grid25_test.py').read_text().split('frames=[]')[0]
exec(src.replace('exec(src)',"""exec(src.replace("call(sy['wr_names'])",""))"""))
exec(Path('scripts/lpg_page43.py').read_text().split('images=')[0].split('page=0;')[1])
import hashlib
for f in range(7):
 u.mem_write(kit+52+223,bytes([f]))
 u.mem_write(0x400313a6,bytes([0x70,f,0x4e,0x75]))
 u.ctl_flush_tb()
 desc=call(0x400c24b0,f)
 stock=[rd(desc+8+4*j) for j in range(8)]
 words={k:v<<8 for k,v in zip(stock,[12,64,96,55,80,40,64,80])}
 a=flt(0);b=flt(127)
 print(f,stock,len(a^b),hashlib.sha256(bytes(u.mem_read(c+32,1024))).hexdigest())
 if f==6:
  assert a!=b
  png('LPG'+str(n),[flt(64)],1,5)
