from op4_coldfire import *
from pages69 import equalizer,pulse
a=kit+52
s=a
ps=0x80040000
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',s)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
u.mem_write(s+222,b'\x06\x07')
def row(s):return [call(env['ext_get'],s,i)&65535 for i in range(16)]
def setv(i,v):call(env['ext_set'],s,i,v)
def get(j):return call(0x4003713c,ps,j)
def edit(j,v):
 call(0x40037b74,ps,j,v,0,0,1,1)
 assert get(j)==v,(j,v,get(j))
def desc(a):return [rd(a+8+4*i) for i in range(8)]
assert desc(call(0x400c2474,38))==[335,337,336,340,339,0,0,333]
assert desc(call(0x400c24b0,7))==list(range(341,349))
assert rd(rd(0x400614ee)+4)==38
assert rd(0x400614e2)>>16==0x7202
assert rd(rd(0x4004db38)+28)==7
print('pulse values',row(s))
put(0x800052a8,s)
frame=0x80005e60
def half(address,v):u.mem_write(address,struct.pack('>H',v))
def tick(on=0):
 half(frame+34,on)
 p=frame+168+2*90
 half(p,32767)
 call(env['env_tick'])
 return rd(p)>>16
def setup(reset,gate=127,steps=0x777f):
 setv(15,0);tick()
 for i,v in enumerate([0,256,64<<8,0,0,256,0x2300,0x4000,5<<8,4<<8,0,0,gate<<8,0,reset<<8,127<<8,steps,0x7777,0x7777,0x7777]):setv(i,v)
 half(frame+216,120*120)
for reset in (0,1):
 setup(reset)
 q=[tick(j in [0,250]) for j in range(360)]
 print('retrigger',reset,q[249:258])
 assert q[249]==0 and q[257]==32767*reset
for gate in (0,31,63,95,127):
 setup(1,gate)
 q=[tick(j==0) for j in range(240)]
 end=next(j for j,x in enumerate(q) if x<32767)
 assert abs(end-(gate+1)*187.5/128)<1
 print('GATE',gate,'release starts at tick',end)
setup(1,63,0x77ff)
q=[tick(i==0) for i in range(325)]
assert min(q[:281])==32767 and q[-1]==0
levels=[]
for i in [7,*range(8,16)]:
 setup(1,127,0x7770+i)
 levels.append([tick(j==0) for j in range(8)][-1])
print('off and 1..8',levels)
assert levels[0]==0 and levels[-1]==32767 and all(a<b for a,b in zip(levels,levels[1:]))
for bpm in (60,120,190):
 setup(1,127,0x7f7f)
 half(frame+216,bpm*120)
 q=[tick(j==0) for j in range(820)]
 for i,y in enumerate(q):
  n=22500/bpm
  if i%n>=4:assert y==(0 if int(i/n)%2 else 32767),(i,bpm,y)
setv(15,0);assert tick()==32767
print('Gate timing, retrigger, merged steps, BPM, bypass PASS')
