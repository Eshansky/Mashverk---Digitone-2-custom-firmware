from pathlib import Path
from struct import unpack
from io import BytesIO
from mashmark import ink,N
d=Path(__file__).parent
f=BytesIO((d/'Mashverk.gif').read_bytes())
assert f.read(6)==b'GIF89a'
w,h,flags,_,_=unpack('<HHBBB',f.read(7))
s=w//128
assert w==128*s and h==64*s and flags&128
palette=f.read(3*(1<<((flags&7)+1)))
def fields():
 a=bytearray()
 while (n:=f.read(1)[0]):a.extend(f.read(n))
 return a
def decode(minimum,body):
 clear=1<<minimum;end=clear+1
 pointer=0;width=minimum+1
 acc=bytearray()
 while True:
  k=int.from_bytes(body[pointer//8:pointer//8+3],'little')>>(pointer%8)&((1<<width)-1)
  pointer+=width
  if k==clear:
   table=[bytes([i]) for i in range(clear)]+[None,None];previous=None
   width=minimum+1;continue
  if k==end:return bytes(acc)
  z=table[k] if k<len(table) else previous+previous[:1]
  assert k<=len(table)
  acc+=z
  if previous:
   table.append(previous+z[:1])
   if len(table)==(1<<width) and width<12:width+=1
  previous=z
j=duration=0
while True:
 marker=f.read(1)
 if marker==b';':break
 if marker==b'!':
  kind=f.read(1);blocks=fields()
  if kind==b'\xf9':duration+=int.from_bytes(blocks[1:3],'little')
  continue
 assert marker==b',' and unpack('<HHHHB',f.read(9))==(0,0,w,h,0)
 pix=decode(f.read(1)[0],fields());im=ink(j)
 ref=b''.join(b''.join(bytes([(x,y) in im])*s for x in range(128))*s for y in range(64))
 assert ref==pix
 j+=1
assert j==N and duration==193
print('PASS GIF raster data, 58 identical native bitmaps at 5x, duration 1.93 s')
