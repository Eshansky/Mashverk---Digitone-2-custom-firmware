from pathlib import Path
exec(Path(__file__).with_name('ui135.py').read_text().split('pics=[]')[0])
import zlib
def export(name):
 z={(x,h) for x in range(128) for h in range(64) if rd(c+32+8*x+4*(h//32))&(1<<(31-h%32))}
 data=b''.join((bytes(1)+b''.join(bytes([247 if (col,63-line) in z else 16])*5 for col in range(128)))*5 for line in range(64))
 (y/(name+'.png')).write_bytes(bytes.fromhex('89504e470d0a1a0a')+chunk(b'IHDR',struct.pack('>IIBBBBB',640,320,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))
ev=0x8007a000
def half(a,v):u.mem_write(a,v.to_bytes(2,"big"))
def r16(a):return int.from_bytes(u.mem_read(a,2),"big")
def key(n,v=1,expect=1):
 for b0 in (v,0):
  u.mem_write(ev,bytes(11)+bytes([b0]))
  ok=call(sy['live77_event'],ev,n)
  assert ok==expect,(n,b0,ok,hex(kit),rd(sy['group138_view']))
def tr(i):key(24+i)
def display():
 return call(sy['live77_draw'],c)
print('addresses',hex(kit),hex(rd(0x800052a0)),hex(sy['group138_view']))
real=0x4210c08c
put(0x800052a0,real)
def sound(t):return real+52+1163*(t-1)
for t in range(1,17):
 u.mem_write(sound(t)+222,bytes([19 if t in (1,12) else 4 if t==9 else 18]))
half(sound(12)+84,2<<11);half(sound(12)+86,0x4742);half(sound(12)+88,0x2140);half(sound(12)+90,0x7500)
s=sound(1);half(s+84,1<<11)
words={252:64<<8,256:64<<8};locked=[]
render()
key(10);tr(4);tr(16);tr(1);tr(9);tr(12);tr(3)
assert display()==1
export('Grid139')
key(12);assert display()==0 and r16(s+86)==0
key(10)
for i in (1,3,4,9,12,16):tr(i)
key(10)
assert display()==0
print('saved',u.mem_read(s+86,6).hex())
assert r16(s+86)==0x4742 and u.mem_read(s+89,1)==b'\x0c' and u.mem_read(s+91,1)==b'\x80'
render();export('Bus139')
key(10);tr(3);tr(4);tr(16);key(10)
assert display()==0 and u.mem_read(s+86,1)==b'\x00'
key(10);tr(2);key(10);assert display()==1
key(12)
put(sy['group138_view'],0)
key(10,1,0)
print('PASS group modal, blocked inputs/own track, confirm, cancel, empty, T16, return to single, YES outside')
