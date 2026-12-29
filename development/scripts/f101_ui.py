from op4_coldfire import *
def name(a):return bytes(u.mem_read(a,16)).split(b'\0')[0]
assert [rd(rd(0x4004db38)+4*j) for j in range(8)]==[0,1,4,3,5,2,6,7]
for i in range(8):
 print(i,name(call(0x400dc3a4,i)),name(call(0x400dc3ca,i)))
 desc=call(0x400c24b0,i)
 if i==6:
  assert name(rd(desc))==name(rd(desc+4))==b'101'
  assert [rd(desc+8+4*j) for j in range(9)]==[45,46,47,48,57,58,59,49,10]
 elif i==7:
  assert name(rd(desc))==b"LPG"
  assert [rd(desc+8+4*j) for j in range(9)]==[45,46,47,48,39,40,0,49,10]
 else:assert desc==0x424329cc+44*i
assert name(call(0x400dc3a4,6))==b'101'
for i in range(18):put(0x42c64cd0+i*4,i+1)
for machine in range(12):
 for filt in range(8):
  for j in range(3):
   assert call(0x400dc02a,66+j,machine,filt)==(1+j+3*(1 if filt==7 else 4 if filt==6 else filt))
for t in range(16):
 a=kit+52+1163*t
 u.mem_write(a+222,bytes([10,t%8]))
call(0x400dde44,0x80030000,kit)
call(0x400ddc52,0x80050000,0x80030000)
vals=[u.mem_read(0x80050000+52+1163*t+223,1)[0] for t in range(16)]
print(vals)
assert vals==[0,1,2,3,4,5,6,7]*2
