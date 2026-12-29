"""Vary the live context on the emulated HW80 UI, leaving all five knobs alone."""
from pathlib import Path
exec(Path('scripts/perf80_render.py').read_text().split('clock(0xffffff00)')[0])
openclose()
base=display()
def part(data,x0,x1,y0,y1):
 return frozenset((x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)
                  if data[x*8+(63-y)//8] & (1<<(y&7)))
def verify(x0,x1,y0,y1):
 d=display()
 changed=part(bytes(a^b for a,b in zip(d,base)),0,127,0,63)
 assert all(x0<=x<=x1 and y0<=y<=y1 for x,y in changed)
 return part(d,x0,x1,y0,y1)
slots=set()
for j in range(128):
 put(0x42c5a9a0,kit-0xef3700+j*98557)
 slots.add(verify(0,14,0,9))
assert len(slots)==128
put(0x42c5a9a0,0)
assert verify(0,14,0,9) not in slots
put(0x42c5a9a0,kit-0xef3700)
assert display()==base
for j in range(16):u.mem_write(kit+20+2*j,bytes([100]))
tracks=set()
for j in range(16):
 u.mem_write(0x42431a6c,bytes([j]))
 tracks.add(verify(1,13,22,35))
assert len(tracks)==16
u.mem_write(0x42431a6c,b'\0')
assert display()==base
heights=[]
for j in range(128):
 u.mem_write(kit+20,bytes([j]))
 heights.append(len(verify(6,8,41,55)))
assert heights==[3*((v*13+63)//127) for v in range(128)]
assert not part(display(),6,8,41,41) and not part(display(),6,8,55,55)
u.mem_write(kit+20,bytes([100]))
assert display()==base
tempos=set()
for tempo in [300,600,885,1000,1200,1255,1400,3000]:
 u.mem_write(0x80005e60+216,struct.pack('>H',tempo*12))
 tempos.add(verify(108,127,0,9))
assert len(tempos)==8
u.mem_write(0x80005e60+216,struct.pack('>H',14400))
assert display()==base
for i in [6,7,8]:
 for d in [1,-1,127,-128]:
  assert turn(i,d) and val(i)==0
  assert display()==base
assert turn(2,5)
assert key(14) and key(11)
assert rd(state+16)==0xffffffff and val(2)==7
openclose()
assert rd(state)==0 and val(2)==0
print('128 pattern slots, invalid slot, 16 tracks, 128 levels and 8 tempos PASS')
print('F-H stationary, value retained on page switch, cleared on exit PASS')
