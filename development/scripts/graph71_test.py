"""Render the production FX page via the real view and the OS focus timers."""
from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('seen.clear()')])
press(yes)
ids=[call(rd(vt+188),view,i) for i in range(8)]
slots=[call(0x400dbcc4,j) for j in ids]
assert slots==[111,113,112,116,109,110,114,115],slots
print('A-H',ids,'stored slots',slots)
timers=[call(0x40113346,view+148,i) for i in range(8)]
assert len(set(timers))==8
def region(f,l,r,b,t):return {(x,y) for x,y in f if l<=x<=r and b<=y<=t}
def envpix(f):return region(f,23,97,29,44)
def bars(f):return region(f,23,121,6,27)
labels=['ATK','GATE','REL','DEP','SPD','LEN','LVL','RSET']
written={}
def text_cb(uc,pc,length,data):
 a=uc.reg_read(UC_M68K_REG_A7)
 x,y=rd(a+12),rd(a+16)
 if x in (33,59,85,111) and y in (0,47):
  written[(x-33)//26+(4 if y==0 else 0)]=bytes(uc.mem_read(rd(a+36),8)).split(b'\0')[0].decode('ascii')
u.hook_add(UC_HOOK_CODE,text_cb,begin=0x40115668,end=0x40115668)
guard=b'\xa7'*16
u.mem_write(c+32+1024,guard)
def draw():
 written.clear()
 f=pixels(handler())
 assert bytes(u.mem_read(c+32+1024,16))==guard
 assert max(y for x,y in f)<54
 return f
base=[40,75,66,96,5,16,8,1]
def render(values=base,bpm=120):
 for i,v in enumerate(values):setval(ids[i],v)
 u.mem_write(0x80005e60+216,struct.pack('>H',bpm*120))
 return draw()
def variant(i,v):
 vals=base.copy()
 vals[i]=v
 return render(vals)
normal=render()
assert written==dict(enumerate(labels)),written
for i in range(3):
 changed=variant(i,10)
 assert envpix(changed)!=envpix(normal) and bars(changed)==bars(normal)
 assert changed^normal==envpix(changed)^envpix(normal)
assert envpix(normal)!=envpix(variant(4,7))
assert envpix(normal)!=envpix(render(bpm=200))
assert normal==render(bpm=0)
assert normal==variant(7,0)
assert bars(normal)!=bars(variant(5,5)) and bars(normal)!=bars(variant(6,1))
changed=variant(3,0)
assert changed^normal and changed^normal==region(changed^normal,102,121,28,44)
short=render([127,16,100,100,5,16,8,1])
long=render([20,110,60,100,5,16,8,1])
assert max(y for x,y in envpix(short)) < max(y for x,y in envpix(long))==43
png('pulse-shapes',[normal,short,long,render([65,87,48,90,3,16,8,0])],2,5)
print('Envelope timing, early closure, DEP dial and steps PASS')
render()
values=['40','75','66','96','1/16','16','8','ON']
for i,ptr in enumerate(timers):
 put(ptr,15)
 focused=draw()
 exp=labels.copy();exp[i]=values[i]
 assert written==dict(enumerate(exp)),(written,exp)
 assert focused^normal
 assert all((y>=46 if i<4 else y<6) and abs(x-(33+26*(i%4)))<=11 for x,y in focused^normal)
 put(ptr,0)
 assert draw()==normal
put(timers[7],20)
off=variant(7,0)
assert written[7]=='OFF',written
on=render()
assert written[7]=='ON' and off!=on
put(timers[7],0)
put(timers[4],15)
png('pulse-edit',[draw(),on],2,4)
put(timers[4],0)
print('8 label/value timers, OFF/ON and label restoration PASS')
for i in range(3):
 render()
 shapes=set()
 for n in range(128):
  setval(ids[i],n)
  shape=envpix(draw())
  assert {x for x,y in shape}==set(range(25,97))
  assert min(y for x,y in shape)==30 and 32<=max(y for x,y in shape)<=43
  shapes.add(frozenset(shape))
 print(labels[i],len(shapes),'distinct shapes')
 assert len(shapes)>15
print('384 ATK/GATE/REL frames PASS')
# Exercise every value shown during a turn. In particular, SPD triplets
# and three-digit numbers have to fit in the original encoder column.
speeds=['1/2','1/4','1/4T','1/8','1/8T','1/16','16T','1/32']
count=0
for i,rid in enumerate(ids):
 render()
 ptr=timers[i]
 low,high=pulse[rid-333][3:5]
 for v in range(low,high+1):
  setval(rid,v)
  put(ptr,10)
  f=draw()
  val=speeds[v] if i==4 else ['OFF','ON'][v] if i==7 else str(v)
  exp=labels.copy();exp[i]=val
  assert written==dict(enumerate(exp)),(written,exp)
  row=region(f,20,123,46,53) if i<4 else region(f,20,123,0,5)
  ref=region(normal,20,123,46,53) if i<4 else region(normal,20,123,0,5)
  assert row^ref and all(abs(x-(33+26*(i%4)))<=11 for x,y in row^ref)
  count+=1
 put(ptr,0)
assert draw() and written==dict(enumerate(labels))
print(count,'encoder value frames PASS')
