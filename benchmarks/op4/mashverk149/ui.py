from lab97 import *
if 'gate' in sys.argv:
 exec(Path('scripts/pulse70_test.py').read_text())
 sys.exit()
source=Path('scripts/track_fx70_test.py').read_text().replace('../benchmarks/op4/hw41/','../benchmarks/op4/mashverk149/fresh/')
source=source.replace("Path('scripts/grid25_test.py').read_text()","Path('scripts/grid25_test.py').read_text().replace('HW74','HW96')")
source=source.replace("seen.clear()\nframe=pixels(handler())","png=lambda *args:None\nseen.clear()\nframe=pixels(handler())")
src=Path('scripts/preview23.py').read_text()
src=src[:src.index('def fmt(')]+(y/'fmt.py').read_text()+src[src.index('u.mem_write(0x400005e0'):]
source=source.replace("Path('scripts/preview23.py').read_text()","src")
source=source.split('left,right,up,down,yes,no=')[0]+'left,right,up,down,yes,no=13,15,11,14,10,12\n'
source=source.replace('[335,337,336,340,339,0,0,333]','[0]*8').replace('view,i) for i','view,i,ps) for i')
source=source[:source.index('from pages69 import pulse')]+source[source.index('assert rd(vt+16)'): ]
exec(compile(source,'trackFX','exec'))
from lab97 import row,y,ext
import zlib
def show(name):
 z=pixels(handler())
 def chunk(k,d):return struct.pack('>I',len(d))+k+d+struct.pack('>I',zlib.crc32(k+d))
 data=b''.join((bytes(1)+b''.join(bytes([247 if (col,63-line) in z else 16])*5 for col in range(128)))*5 for line in range(64))
 (y/(name+'.png')).write_bytes(bytes.fromhex('89504e470d0a1a0a')+chunk(b'IHDR',struct.pack('>IIBBBBB',640,320,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))
def ids():return [call(rd(vt+188),view,i,ps) for i in range(8)]
assert page(1)==38
press(no) if False else None
baseline=row(snd)
print('Before',baseline,ids())
show('pg');press(yes);show('edit');press(no)
def turn(id,delta):
 ev=0x80091100
 put(ev+12,id,delta&0xffffffff,0)
 assert call(rd(vt+68),view,ev)&255==1
def heldcheck():
 g0=rd(view+108)
 g=0x80090000
 put(view+108,g)
 for i in range(4):
  put(g+600,0,0,0,0,0x01000000)
  put(g+600+4*i,1<<(i+10))
  ref=row(snd)
  for j in range(1,9):
   turn(j,1);turn(j,-1)
  press(yes);press(right)
  assert row(snd)==ref and ids()[0]!=0
 put(view+108,g0)
for id in [*range(333,341),350,351,352]:
 assert call(rd(vt+140),view,id)&255==0
for id in range(1,321):assert call(rd(vt+140),view,id)&255==call(0x40064ccc,view,id)&255
heldcheck()
press(right);show('menu');assert ids()==[0]*8
m1=pixels(handler())
press(up);show('menupg');m0=pixels(handler())
assert m0!=m1
press(up);assert pixels(handler())==m0
press(down);assert ids()==[0]*8 and pixels(handler())==m1
for j in range(1,9):
 turn(j,-1);assert pixels(handler())==m1
turn(9,-1);assert pixels(handler())==m0
turn(9,1);assert pixels(handler())==m1
u.mem_write(0x42431a6c,b'\x0f');show('menu16');u.mem_write(0x42431a6c,b'\0')
press(no);assert baseline==row(snd)
press(left);press(yes)
print('shift',row(snd),ids(),get(350),get(351),get(352))
assert ids()==[350,351,0,352,0,0,0,0]
assert row(snd)[13]==0xb053
assert (get(350),get(351),get(352))==(20,0,48)
show('shift');heldcheck()
for j in range(127):
 for k,n in [(350,j-63),(351,j%2),(352,j+1)]:
  call(0x40037b74,ps,k,(n*256)&0xffffffff,0,0,1,1)
  assert (get(k)&255)==n&255,(n,k,get(k))
assert row(snd)[13]==0xff7e
show('max')
call(0x40037b74,ps,350,(-63*256)&0xffffffff,0,0,1,1);show('minus')
call(0x40037b74,ps,350,63*256,0,0,1,1)
call(0x40037b74,ps,351,256,0,0,1,1)
show('wide')
snapshot=row(snd)
for k in range(333,341):call(0x40037b74,ps,k,256,0,0,1,1)
assert row(snd)==snapshot
press(right);press(yes)
assert row(snd)==baseline
show('pgback')
for k in (350,351,352):call(0x40037b74,ps,k,256,0,0,1,1)
assert row(snd)==baseline
press(right);press(yes)
def track(a):u.mem_write(ps+1026,struct.pack('>I',a));u.ctl_remove_cache(ps+1024,ps+1032)
other=snd+1163
press(left);track(other);press(yes)
assert row(other)[13]==0 and row(snd)[13]==0xb053
assert ids()==[335,337,336,340,339,0,0,333]
track(snd);assert ids()==[350,351,0,352,0,0,0,0]
assert page(0)==16;assert ids()!=[350,351,0,352,0,0,0,0]
print('Native FX1, pulse editor, cancel/confirm, track swap, 381 writes, isolation PASS')
