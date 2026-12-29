"""One process edits serialized pattern kits, a fresh ColdFire reads them.
Run with 'save' then 'restore' and one temporary file. No device I/O."""
from op4_coldfire import *
import sys
which=sys.argv[1]
file=Path(sys.argv[2])
image=0x80030000
size=10752
fx=kit+18660
if which=='save':
 exec(Path('scripts/diff68_test.py').read_text().split('turn(70,91)')[0])
 kits=[]
 for v in [63,0,1,127,91,64]:
  turn(70,43)
  turn(32,v);turn(34,20);turn(39,44)
  u.mem_write(image,bytes(size))
  call(0x400dde44,image,kit,0)
  saved=bytes(u.mem_read(image,size))
  assert saved.count(b'DIF+')==1
  offset=saved.index(b'DIF+')-156
  row=image+offset
  turn(70,v);turn(34,v)
  if v%2:dispatch([70,34],True)
  else:dispatch([70],False);dispatch([34],False)
  changed=bytes(u.mem_read(image,size))
  kits.append(changed)
  # Full kit save must produce exactly the same bytes as individual edits.
  call(0x400dde44,image,kit,0)
  full=bytes(u.mem_read(image,size))
  assert changed==full,(v,[(i,x,y) for i,(x,y) in enumerate(zip(changed,full)) if x!=y][:8])
 file.write_bytes(b''.join(kits))
 print('Pattern working mirror matches whole-kit save, offset',offset)
elif which=='restore':
 data=file.read_bytes()
 assert len(data)==6*size
 for i in [3,0,2,1,4,5,0,1]:
  v=[63,0,1,127,91,64][i]
  u.mem_write(image,data[i*size:(i+1)*size])
  call(0x400ddc52,kit,image)
  got=[rd(fx+2*j)>>24 for j in (70,32,34,39)]
  assert got==[v,v,v,44],(v,got)
  print('kit',i,'DIFF + parameters',got)
 print('Fresh-process load PASS')
else:raise ValueError(which)

