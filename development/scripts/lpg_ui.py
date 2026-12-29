from op4_coldfire import *
def name(a):return bytes(u.mem_read(a,16)).split(b'\0')[0]
assert [rd(rd(0x4004db38)+4*j) for j in range(7)]==[0,1,4,3,5,2,6]
for i in range(7):
 print(i,name(call(0x400dc3a4,i)),name(call(0x400dc3ca,i)))
 desc=call(0x400c24b0,i)
 if i==6:
  assert name(rd(desc))==b"LPG"
  assert [rd(desc+8+4*j) for j in range(9)]==[45,46,47,48,39,40,331,49,10]
 else:assert desc==0x424329cc+44*i
assert name(call(0x400dc3a4,6))==b'LPG'
for i in range(18):put(0x42c64cd0+i*4,i+1)
for machine in range(13):
 for filt in range(7):
  for j in range(3):
   assert call(0x400dc02a,66+j,machine,filt)==((331 if filt==6 and j==0 else 1+j+3*(1 if filt==6 else filt)))
for t in range(16):
 a=kit+52+1163*t
 u.mem_write(a+222,bytes([10,t%7]))
call(0x400dde44,0x80030000,kit)
call(0x400ddc52,0x80050000,0x80030000)
vals=[u.mem_read(0x80050000+52+1163*t+223,1)[0] for t in range(16)]
print(vals)
assert vals==[i%7 for i in range(16)]
a=0x468fffcc+331*60
assert rd(a+4)==66 and rd(a+12)==32512 and rd(a+16)==16384 and name(rd(a+48))==b'DAMP'
assert call(0x400c2418,331)==call(0x400c2418,40)
assert call(rd(0x40039572),331)==0x1e00
for v in [0,1,32,64,96,126,127]:
 a=kit+52
 u.mem_write(a+223,b'\x06')
 u.mem_write(a+152,struct.pack('>H',v<<8))
 call(0x400dde44,0x80030000,kit)
 call(0x400ddc52,0x80050000,0x80030000)
 assert bytes(u.mem_read(0x80050000+52+152,2))==struct.pack('>H',v<<8)
print('DAMP record, MOD mask, kit persistence OK')
ps=0x80040000;snd=kit+52
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
for v in range(128):
 call(0x40037b74,ps,331,v<<8,0,0,1,1)
 assert call(0x4003713c,ps,331)==v<<8,v
print('DAMP 128 values OK')
