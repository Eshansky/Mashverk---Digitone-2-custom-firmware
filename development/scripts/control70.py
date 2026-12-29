"""Count ColdFire instructions in the gate. Page routing is tested in track_fx70_test."""
from op4_coldfire import *
from unicorn import UC_HOOK_CODE
addr=0x80005e60
def half(address,v):u.mem_write(address,struct.pack('>H',v))
def vol(i):return addr+348+146*i
half(addr+216,14400)
count=0
def count_code(uc,a,n,_):
 global count
 count+=1
u.hook_add(UC_HOOK_CODE,count_code,begin=0x46800000,end=0x46804000)
def measure():
 global count
 count=0
 for i in range(16):half(vol(i),20000)
 call(env['env_tick'])
 return count
for i in range(16):
 key=kit+52+1163*i
 put(0x800052a8+i*4,key)
 u.mem_write(key+222,b'\7')
print('No MOD or Gate',measure())
for mask in [0,1,255,65535]:
 for i in range(16):
  key=kit+52+1163*i
  for k,v in [(8,5<<8),(9,4<<8),(10,0),(11,0),(12,127<<8),(16,0xfca7),(15,32512 if (mask>>i)&1 else 0)]:
   call(env['ext_set'],key,k,v)
 half(addr+34,65535);measure();half(addr+34,0)
 print('16 sounds, gates active',bin(mask).count('1'),'instructions',measure())
for t in range(8):
 measure()
 assert all(0<=rd(vol(i))>>16<=20000 for i in range(16))
assert all(rd(vol(i))>>16==0 for i in range(16))
print('Gate x16 independent PASS')
