"""Use the packed view and actual stock arrow code, including FX page changes."""
from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('seen.clear()')])
print(hashlib.sha256(Path('../builds/OP4-HW73-candidate.syx').read_bytes()).hexdigest())
# Outside services: global page navigation preference, title notification, disposal.
for addr in (0x4003e40e,0x40046fce,0x400bb830,0x4005628c,0x401ccbee):
 constant(addr,0)
def audio():return tuple(call(env['ext_get'],snd,j)&65535 for j in range(20))
def current():return call(rd(vt+136),view)
def draw():
 frame=pixels(handler())
 assert all(0<=x<128 and 0<=y<54 for x,y in frame)
 return frame
def overview(f):return (51,7) in f and (22,11) in f and (24,47) in f
def edit(f):return (105,19) in f and (21,13) in f and (22,11) not in f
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
# Sweep all eight knobs on the compact overview, independently of editor timers.
names=['ATK','GATE','REL','DEP','SPD','LEN','LVL','RSET']
ids=[call(rd(vt+188),view,i) for i in range(8)]
timers=[call(0x40113346,view+148,i) for i in range(8)]
speeds=['1/2','1/4','1/4T','1/8','1/8T','1/16','16T','1/32']
record={}
def label(uc,pc,length,data):
 a=uc.reg_read(UC_M68K_REG_A7)
 x,y=rd(a+12),rd(a+16)
 if x in (33,59,85,111) and y in (0,38):
  record[(x-33)//26+(4 if y==0 else 0)]=bytes(uc.mem_read(rd(a+36),8)).split(bytes(1))[0].decode('ascii')
u.hook_add(UC_HOOK_CODE,label,begin=0x40115668,end=0x40115668)
guard=bytes([0xa9])*32
u.mem_write(c+32+1024,guard)
count=0
for i,rid in enumerate(ids):
 shapes=set()
 low,high=pulse[rid-333][3:5]
 for v in range(low,high+1):
  setval(rid,v)
  record.clear()
  put(timers[i],10)
  f=draw()
  assert overview(f)
  assert u.mem_read(c+32+1024,32)==guard
  expected=names.copy()
  expected[i]=speeds[v] if i==4 else ['OFF','ON'][v] if i==7 else str(v)
  assert record==dict(enumerate(expected)),(record,expected)
  if i<4:
   x=26+26*i
   shapes.add(sum((x+j,49) in f for j in range(15)))
  count+=1
 if i<4:assert shapes==set(range(16))
 put(timers[i],0)
 record.clear()
 assert overview(draw()) and record==dict(enumerate(names))
assert count==546
print(count,'overview frames, 4 meters, 8 timers, guard bytes PASS')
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
  assert {x for x in range(40,104) if (x,6) in f}==set(range(40+4*ix,43+4*ix))
  press(no)
  f=draw()
  assert overview(f)
  assert {x for x in range(49,96) if (x,19) in f}=={49+3*ix,50+3*ix}
  press(yes)
  press(right)
 assert cursor()==0
 press(left)
 assert cursor()==length-1
 press(right)
 press(no)
 assert audio()==frozen
print('136 cursor positions at LEN 1..16 in both views, wrap and unmodified steps PASS')
