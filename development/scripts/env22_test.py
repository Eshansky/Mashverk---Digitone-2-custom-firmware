from op4_coldfire import *
put(0x42432c00+44*6,kit,kit)
page=call(0x400c2474,37)
ids=[321,322,323,325,327,0,324,329]
assert [rd(page+8+j*4) for j in range(8)]==ids
print(bytes(u.mem_read(rd(page),12)))
s=kit+52
a=0x80050000+52
u.mem_write(s+222,bytes([10,6]))
def row(s):return [call(env['ext_get'],s,i)&65535 for i in range(8)]
print(row(s))
def setv(i,v):call(env['ext_set'],s,i,v)
for i,v in enumerate([0,256,64<<8,67<<8,0,256,0x2300,0x5000]):setv(i,v)
call(0x400dde44,0x80030000,kit)
call(0x400ddc52,0x80050000,0x80030000)
print(row(s),row(a))
assert row(s)==row(a) and u.mem_read(a+222,2)==bytes([10,6])
put(0x800052a8,s)
frame=0x80005e60
def tick(on,off,slot=67):
 put(frame+34,(on<<16)|off)
 p=frame+168+2*slot
 u.mem_write(p,b'\x40\0')
 call(env['env_tick'])
 return int.from_bytes(u.mem_read(p,2),'big')
put(0x42c64cd0+12,0,39,40)
print([call(0x400dc02a,k,10,6) for k in (32,67,68)])
print(tick(1,0),tick(0,0),tick(0,1))
assert tick(1,0)>16384 and tick(0,1)==16384
setv(3,66<<8);assert tick(1,0,66)>16384;setv(3,67<<8)
setv(7,0x3000)
assert tick(1,0)<16384
setv(7,0x4000)
assert tick(1,0)==16384
print('ADS release, depth polarity, zero, kit roundtrip OK')
from unicorn import UC_HOOK_CODE
seen=[]
def observe(uc,pc,n,_):
 m=rd(uc.reg_read(UC_M68K_REG_A7)+4)
 seen.append(int.from_bytes(u.mem_read(m+36,2),'big'))
u.hook_add(UC_HOOK_CODE,observe,begin=0x40137726,end=0x40137726)
put(0x42c64b3c+4,75)
setv(3,256);setv(7,0x5000)
tick(1,0)
u.mem_write(0x80004000,bytes.fromhex("a93c000000204e75"))
call(0x80004000)
m=0x800068e4
u.mem_write(m+36,b'\x40\0')
call(rd(0x400272d6),m,0x10000,65535,65535,0x80030000,0x80030100,0)
print('LFO 1 speed',seen)
assert seen[0]>16384 and u.mem_read(m+36,2)==b'\x40\0'
ps=0x80040000;snd=s
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
for rec,value in [(321,39<<8),(322,70<<8),(323,88<<8),(325,109<<8),(327,0),(324,32<<8),(329,0x5000)]:
 call(0x40037b74,ps,rec,value,0,0,1,1)
 result=call(0x4003713c,ps,rec)
 print(rec,value,result)
 assert result==value
assert tick(1,0,32)>16384
# 16 separate sounds, same target, alternating on/off masks and opposite depths.
for i in range(16):
 key=s+1163*i
 u.mem_write(key+222,bytes([10,6]))
 put(0x800052a8+i*4,key)
 for k,v in enumerate([0,256,64<<8,67<<8,0,256,0x2300,0x3000 if i%2 else 0x5000]):
  call(env['ext_set'],key,k,v)
def checkmask(on,off):
 put(frame+34,(on<<16)|off)
 for i in range(16):u.mem_write(frame+146*i+302,b'\x40\0')
 call(env['env_tick'])
 for i in range(16):
  y=int.from_bytes(u.mem_read(frame+146*i+302,2),'big')
  assert (y==16384 if off&(1<<i) else y<16384 if i%2 else y>16384),(i,y)
checkmask(65535,0)
checkmask(0x5555,0xaaaa)
checkmask(0xaaaa,0x5555)
checkmask(0,65535)
call(0x400dde44,0x80030000,kit)
call(0x400ddc52,0x80050000,0x80030000)
for i in range(16):assert row(s+1163*i)==row(a+1163*i)
print('16 independent envelope states, masks and 16 sound roundtrip OK')
