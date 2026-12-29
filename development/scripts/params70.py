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
for j,(label,name,slot,lo,hi,init) in enumerate(pulse+equalizer,333):
 rec=0x468fffcc+60*j
 assert rd(rec+4)==slot and rd(rec+8)==lo<<8 and rd(rec+12)==hi<<8
 assert bytes(u.mem_read(rd(rec+48),len(label)))==label.encode()
 assert call(0x400c2418,j)==call(0x400c2418,74 if j in (333,334,338,339) else 40)
 if j>=341:
  for t in range(15):assert call(0x400dc02a,slot,t,7)==j,(t,j,slot)
 for v in range(lo,hi+1):
  edit(j,v<<8)
 print(j,label,'OK')
print('Full slot ranges PASS')
