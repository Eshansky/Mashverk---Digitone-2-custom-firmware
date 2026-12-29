"""Replay all 638 useful encoder positions on the packed PERF screen.
Write authentic bits from the ColdFire canvas, no drawing in this test."""
from pathlib import Path
import hashlib
exec(Path('scripts/live80_ui.py').read_text().split("if rev=='77':\n func(1)")[0])
print(hashlib.sha256(Path('../builds/OP4-HW80-candidate.syx').read_bytes()).hexdigest())
out=Path('../benchmarks/op4/hw41')
screen=0x44040000
put(screen+20,screen+20,screen+20,screen+20,0)
tick=0x4058e8d4
def clock(x):put(tick,x&0xffffffff)
def poll():
 call(sy['wr_poll'],screen)
def display():
 assert call(sy['live77_draw'],c)==1
 assert u.mem_read(c+32+1024,16)==guard
 return bytes(u.mem_read(c+32,1024))
def head(v):
 return bytes(b for j,b in enumerate(v) if j%8==7)
def setpos(i,t):
 diff=t-val(i+1)
 while abs(diff)>3:
  d=min(64,(abs(diff)+3)//2)
  assert turn(i+1,d if diff>0 else -d)
  diff=t-val(i+1)
 assert turn(i+1,diff)
 assert val(i+1)==t
clock(0xffffff00)
openclose()
idle=display()
assert turn(2,1)
a=display()
assert head(a)!=head(idle)
clock(0xffffff00+1574)
poll()
assert display()==a
# Last turn refreshes the lifetime, even across a 32-bit counter rollover.
assert turn(2,1)
clock(0xffffff00+1575)
poll()
assert rd(state+16)==1
clock(0xffffff00+1574+1575)
assert not u.mem_read(screen+32,1)[0] or call(sy['wr_screen'],screen,c) is not None
poll()
assert rd(state+16)==0xffffffff and u.mem_read(screen+32,1)[0]
assert head(display())==head(idle) and val(2)==2
call(sy['wr_screen'],screen,c)
poll()
assert not u.mem_read(screen+32,1)[0]
assert key(12)
assert display()==idle
print('Popup refresh, rollover, expiry and idle redraw PASS')
with (out/'perf80-all.bin').open('wb') as f:
 f.write(idle)
 for i in range(5):
  start,end=(-63,63) if i<2 else (0,127)
  assert turn(i+1,-128)
  for v in range(start,end+1):
   if v!=start:assert turn(i+1,1)
   assert val(i+1)==v
   if i==1 and v in (-63,-62,0,63):draw('incense'+str(v))
   f.write(display())
  assert turn(i+1,127) and val(i+1)==end
  assert key(12) and display()==idle
  print('All positions',i+1,flush=True)
 assert key(14)
 f.write(display())
 for t in (1,3,7,10,12,13):assert key(25+t)
 f.write(display())
 assert key(11)
 assert display()==idle
# Demonstrate real-time changes to the status fields and multiple track digits.
put(0x42c5a9a0,kit-0xef3700+127*98557)
u.mem_write(0x42431a6c,b'\x0f')
u.mem_write(kit+20+30,b'\x7f')
u.mem_write(0x80005e60+216,struct.pack('>H',140*120))
draw('context')
put(0x42c5a9a0,kit-0xef3700)
u.mem_write(0x42431a6c,b'\0')
u.mem_write(0x80005e60+216,struct.pack('>H',14400))
assert display()==idle
print('Input sweep and 1 KiB canvas guard PASS')
# The preview is made from the same emulated canvas during actual queue events.
clock(0)
with (out/'perf80-tour.bin').open('wb') as f:
 def frame(ms):
  f.write(struct.pack('>I',ms)+display())
 def rest():
  clock(rd(tick)+1575)
  poll()
  frame(600)
 frame(750)
 for k,points in enumerate(([-49,34,-23],[-63,63,0],[127,96],[127,83],[127,0])):
  for target in points:
   v=val(k+1)
   steps=max(1,round(abs(target-v)/(5 if k==1 else 9)))
   for j in range(1,steps+1):
    setpos(k,round(v+(target-v)*j/steps))
    frame(60 if j!=steps else 400)
  rest()
 assert key(14)
 frame(750)
 for j in [1,3,7,10,12,13]:
  assert key(25+j)
  frame(170)
 frame(780)
 assert key(11)
 frame(1000)
openclose()
print('PERF preview recorded')
