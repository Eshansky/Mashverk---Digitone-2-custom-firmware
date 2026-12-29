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
assert desc(call(0x400c2474,38))==list(range(333,341))
assert desc(call(0x400c24b0,7))==list(range(341,349))
assert rd(rd(0x400614ee)+4)==38
assert rd(0x400614e2)>>16==0x7202
assert rd(rd(0x4004db38)+28)==7
print('pulse values',row(s))
for j,(label,name,slot,lo,hi,init) in enumerate(pulse+equalizer,333):
 rec=0x468fffcc+60*j
 assert rd(rec+4)==slot and rd(rec+8)==lo<<8 and rd(rec+12)==hi<<8
 assert bytes(u.mem_read(rd(rec+48),len(label)))==label.encode()
 assert call(0x400c2418,j)==call(0x400c2418,74 if j in (333,334,337,338,339) else 40)
 if j>=341:
  for t in range(15):assert call(0x400dc02a,slot,t,7)==j,(t,j,slot)
 for v in range(lo,hi+1):
  edit(j,v<<8)
 print(j,label,'OK')
for k in range(16):
 edit(337,(k+1)<<8);edit(338,(k%4)<<8)
for k in range(16):
 edit(337,(k+1)<<8);assert get(338)==(k%4)<<8
for i in range(16):
 s=a+1163*i
 u.mem_write(s+222,bytes([6,7]))
 for j,w in enumerate([i,127-i,64+i,67,48,i%2,35,0,7,16-i,11+i,127-i,0,0,1-i%2,127-i]):
  setv(j,((w<<8) if j not in (7,12,13) else {7:12345+i,12:0x1234+i,13:0xfff0+i}[j]))
print('all slots OK')
call(0x400dde44,0x80030000,kit)
call(0x400ddc52,0x80050000,0x80030000)
for i in range(16):
 src=a+1163*i;dest=0x80050000+52+1163*i
 assert row(src)==row(dest),(i,row(src),row(dest))
 assert u.mem_read(dest+223,1)==b'\x07'
 for _,__,k,*_ in equalizer:assert u.mem_read(src+20+2*k,2)==u.mem_read(dest+20+2*k,2),k
print('16 simultaneous MOD and Pulse + EQ saved and reloaded')
s=a
put(0x800052a8,s)
frame=0x80005e60
def half(address,v):u.mem_write(address,struct.pack('>H',v))
def tick(on=0):
 half(frame+34,on)
 p=frame+168+2*90
 half(p,32767)
 call(env['env_tick'])
 return rd(p)>>16
for i,v in enumerate([0,256,64<<8,0,0,256,0x2300,0x4000,5<<8,16<<8,0,0,0x3333,0x3333,256,127<<8]):setv(i,v)
for bpm in (60,120,190):
 half(frame+216,bpm*120)
 q=[tick(j==0) for j in range(820)]
 print('timing',bpm,[i for i in range(1,len(q)) if q[i-1]!=q[i]][:10],min(q),max(q))
 for i,y in enumerate(q):
  n=22500/bpm
  if i%n>=4:assert y==(0 if int(i/n)%2 else 32767),(i,bpm,y)
setv(15,0);assert tick()==32767
print('PULSE PASS')
