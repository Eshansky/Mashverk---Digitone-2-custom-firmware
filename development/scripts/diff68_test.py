"""FX edit events to working-project mirror, then restore from its bytes alone."""
from op4_coldfire import *
import sys
a=0x80060000; vt=a+256; ev=a+512; slots=a+800
row=0x80030000; fx=kit+18660; dest=0x80050000
put(a,vt);put(vt+40,a+1024);put(a+1024,0x203c0000);put(a+1026,fx);u.mem_write(a+1030,b'\x4e\x75')
def dispatch(keys,multi):
 if multi:
  put(slots,*keys);put(ev,0x401db764,slots,slots+4*len(keys),slots+4*len(keys))
 else:put(ev,0x401db754,keys[0])
 call(0x4002ffca,a,row,ev)
def turn(slot,value):u.mem_write(fx+slot*2,struct.pack('>H',value<<8))
def restore():
 u.mem_write(dest,bytes([0xa5])*206)
 assert call(0x400dcd8c,dest,row,0)&255
 return rd(dest+140)>>24
turn(70,91)
dispatch([70],False)
print('working copy',hex(rd(row+4)),hex(rd(row+156)),'restored',restore(),flush=True)
if 'before' in sys.argv:
 assert restore()==0 and rd(row+4)>>16==91<<8
 dispatch([70],True);assert restore()==0
 print('HW67 lost DIFF in single and multiple edit events')
 sys.exit()
assert restore()==91 and rd(row+4)==0
for multi in [False,True]:
 for v in range(127,-1,-1):
  u.mem_write(row-4,bytes([0x45])*168);put(row,0)
  turn(70,v);turn(34,(v+5)%128);turn(39,(v+8)%128)
  seq=[34,70,39,70] if multi else [70]
  expected=bytearray(u.mem_read(row-4,168))
  for q in seq:
   if q==70:struct.pack_into('>I',expected,160,0x44494600|v if v else 0)
   else:struct.pack_into('>H',expected,8+2*call(0x400dccfa,16,q),rd(fx+2*q)>>16)
  dispatch(seq,multi)
  assert u.mem_read(row-4,168)==expected,(multi,v)
  assert restore()==v,(multi,v)
  turn(70,(v+1)%128)
  dispatch([35],multi)
  assert restore()==v
print('128 values x single/list mix, clear and neighbors PASS')
for multi in [True,False]:
 for q in range(25,70):
  turn(q,q+5);u.mem_write(row,bytes(160));put(row+156,0x4449465a)
  dispatch([q],multi)
  assert rd(row+4+2*call(0x400dccfa,16,q))>>16==(q+5)<<8
  assert restore()==90
print('45 stock FX controls unchanged in both paths')

