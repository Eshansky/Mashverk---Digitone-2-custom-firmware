"""Render the two hardware pages, using the native font and selection timers."""
from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('seen.clear()')])
print(hashlib.sha256(Path('../builds/OP4-HW74-candidate.syx').read_bytes()).hexdigest())
def ids():return [call(rd(vt+188),view,i) for i in range(8)]
def desc():return [rd(call(0x400c2474,38)+8+4*i) for i in range(8)]
modes=[[335,337,336,340,339,0,0,333],[335,337,336,340,338,0,0,334]]
timers=[call(0x40113346,view+148,i) for i in range(8)]
assert len(set(timers))==8
guard=b'\xa7'*16
u.mem_write(c+32+1024,guard)
def region(f,l,r,b,t):return {(x,y) for x,y in f if l<=x<=r and b<=y<=t}
def envpix(f):return region(f,23,97,40,52)
def dep(f):return region(f,100,122,33,52)
def bars(f):return region(f,20,123,0,30)
def label(uc,pc,length,data):
 a=uc.reg_read(UC_M68K_REG_A7)
 x,y=rd(a+12),rd(a+16)
 if x>=20:written[x,y]=bytes(uc.mem_read(rd(a+36),8)).split(b'\0')[0].decode('ascii')
u.hook_add(UC_HOOK_CODE,label,begin=0x40115668,end=0x40115668)
written={}
def draw():
 written.clear()
 z=pixels(handler())
 assert bytes(u.mem_read(c+32+1024,16))==guard
 assert max(y for x,y in z)<54
 return z
base=[40,75,66,96,5,16,8,1]
logical=[335,337,336,340,333,334,338,339]
def render(values=base,bpm=120):
 for j,v in zip(logical,values):setval(j,v)
 u.mem_write(0x80005e60+216,struct.pack('>H',bpm*120))
 return draw()
def variant(i,v):
 vals=base.copy()
 vals[i]=v
 return render(vals)
labels=['ATK','GATE','REL','DEP']
speeds=['1/2','1/4','1/4T','1/8','1/8T','1/16','16T','1/32']
depth={};covered=set()
for edit in [False,True]:
 if edit:press(yes)
 assert ids()==desc()==modes[edit],(edit,ids(),desc())
 assert all(rd(timers[k])==0 for k in (4,7))
 normal=render()
 for i in (5,6):
  put(timers[i],15)
  assert draw()==normal
  put(timers[i],0)
 count=0
 for i,j in enumerate(ids()):
  if not j:continue
  render()
  low,high=pulse[j-333][3:5]
  shapes=set()
  for v in range(low,high+1):
   setval(j,v)
   put(timers[i],10)
   f=draw()
   covered.add((j,v))
   top=labels.copy()
   if i<4:top[i]=str(v)
   assert [written[33+k*26,34] for k in range(4)]==top
   if i==3 or (not edit and i<4):
    x=26+26*i
    shapes.add(sum((x+a,45) in f for a in range(15)))
   if edit:
    assert written[27,13]=='LEV' and written[112,13]=='LEN'
    assert written[27,22]==str(v if i==4 else 8)
    assert written[112,22]==str(v if i==7 else 16)
    assert not {'RSET','SPD'}&set(written.values())
    if i==3:assert dep(f)==depth[v]
   else:
    assert written[30,1]==(['OFF','ON'][v] if i==4 else 'RSET')
    assert written[113,1]=='SPD' and written[113,18]==speeds[v if i==7 else 5]
    assert not {'LEV','LEN','LVL'}&set(written.values())
    if i==3:depth[v]=dep(f)
   count+=1
  put(timers[i],0)
  if shapes:assert shapes==set(range(16))
  assert render()==normal
 assert count==[522,536][edit]
 print(('overview','editor')[edit],count,'frames PASS')
 if not edit:
  arr=[]
  for k in range(8):
   setval(333,k);setval(339,k%2);arr.append(draw())
  png('speeds',arr,2,4)
  put(timers[4],12);put(timers[7],12)
assert len(covered)==546
print('546 parameter values, 128 identical DEP frames, 2 maps, timer reset and guard bytes PASS')
normal=render()
for i in range(3):
 assert envpix(variant(i,10))!=envpix(normal)
 assert bars(variant(i,10))==bars(normal)
assert envpix(normal)!=envpix(variant(4,7))
assert envpix(normal)!=envpix(render(bpm=200))
assert normal==render(bpm=0)
assert normal==variant(7,0)
assert bars(normal)!=bars(variant(5,5)) and bars(normal)!=bars(variant(6,1))
changed=variant(3,0)
assert changed^normal and changed^normal==dep(changed)^dep(normal)
short=render([127,16,100,100,5,16,8,1])
long=render([20,110,60,100,5,16,8,1])
assert max(y for x,y in envpix(short)) < max(y for x,y in envpix(long))==51
png('pulse-shapes',[normal,short,long,render([65,87,48,90,3,16,8,0])],2,5)
for i in range(3):
 render()
 shapes=set()
 for n in range(128):
  setval(logical[i],n)
  shape=envpix(draw())
  assert {x for x,y in shape}==set(range(25,97))
  assert min(y for x,y in shape)==41 and 43<=max(y for x,y in shape)<=51
  shapes.add(frozenset(shape))
 print(labels[i],len(shapes),'distinct shapes')
 assert len(shapes)>15
print('384 ATK/GATE/REL frames PASS')
put(timers[4],10);put(timers[7],10)
press(no)
assert ids()==desc()==modes[0] and all(rd(timers[k])==0 for k in (4,7))
print('Return to overview mapping PASS')
