"""Use the packed view and actual stock arrow code, including FX page changes."""
from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('seen.clear()')])
print(hashlib.sha256(Path('../builds/OP4-HW74-candidate.syx').read_bytes()).hexdigest())
# Outside services: global page navigation preference, title notification, disposal.
for addr in (0x4003e40e,0x40046fce,0x400bb830,0x4005628c,0x401ccbee):
 constant(addr,0)
def audio():return tuple(call(env['ext_get'],snd,j)&65535 for j in range(20))
def current():return call(rd(vt+136),view)
def draw():
 frame=pixels(handler())
 assert all(0<=x<128 and 0<=y<54 for x,y in frame)
 return frame
def overview(f):return (52,0) in f and (25,14) in f and (24,46) in f and (35,19) in f
def edit(f):return (101,19) in f and (18,13) in f and (94,0) in f and (35,19) in f
arrivals=[]
def trace(uc,pc,length,data):arrivals.append(pc)
for addr in (0x4006787c,0x4006835e,rd(vt+128),0x4005628c):
 u.hook_add(UC_HOOK_CODE,trace,begin=addr,end=addr)
def move(k,pageid):
 arrivals.clear()
 assert key(k)==1
 assert arrivals==[0x4006787c,0x4006835e,rd(vt+128),0x4005628c],arrivals
 key(k,16)
 assert current()==pageid
before=audio()
assert overview(draw())
for n in range(40):
 move(up,16)
 move(down,38)
 assert cursor()==0
 assert key(yes)==1 and key(yes,9)==1 and key(yes,16)==1
 assert edit(draw())
 arrivals.clear()
 for k in (left,right):press(k)
 assert key(no)==1 and key(no,9)==1 and key(no,16)==1
 assert not arrivals,arrivals
 assert overview(draw())
assert audio()==before
print('40 stock FX1/FX2 round trips, YES/NO press, repeat and release PASS')
press(yes)
assert key(right)==1 and cursor()==1
assert key(right,9)==1 and cursor()==2
assert key(right,16)==1 and cursor()==2
press(up)
setval(338,3)
z=audio()
press(no)
move(up,16)
move(down,38)
assert audio()==z and get(338)==3
press(yes)
press(down)
assert get(338)==3
press(up)
assert audio()==z
press(no)
# Page changes through view refresh must also close the editor.
press(yes)
assert edit(draw())
assert page(0)==16
draw()
assert page(1)==38 and overview(draw())
print('FX page refresh closes editor PASS')
# Check all 136 positions. Walking the cursor cannot modify the underlying bytes.
for length in range(1,17):
 setval(334,length)
 press(yes)
 while cursor():press(left)
 frozen=audio()
 for ix in range(length):
  assert cursor()==ix
  f=draw()
  assert edit(f)
  assert {x for x in range(37,100) if (x,8) in f}==set(range(37+4*ix,40+4*ix))
  plot={(x,y) for x,y in f if 35<=x<=101 and 10<=y<=31}
  press(no)
  f=draw()
  assert {(x,y) for x,y in f if 35<=x<=101 and 10<=y<=31}==plot
  assert not any((x,8) in f for x in range(37,100))
  assert overview(f)
  assert all((37+4*j,12) in f for j in range(length))
  assert all((37+4*j,12) not in f for j in range(length,16))
  press(yes)
  assert {(x,y) for x,y in draw() if 35<=x<=101 and 10<=y<=31}==plot
  press(right)
 assert cursor()==0
 press(left)
 assert cursor()==length-1
 press(right)
 press(no)
 assert audio()==frozen
print('136 cursor positions at LEN 1..16, overview lengths, wrap and unmodified steps PASS')
print('136 identical 67x22 plots across NO and YES PASS')
