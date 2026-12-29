"""Feed four serialized, insert-only trig lists to the native BUS IRQ path."""
from testcf145 import *
from live136 import tables
import lanes146 as l
from transmit146 import targets,putfx
tables();prep()
l.snd=snd
l.tab=0x41404000;l.tmp=0x41410000;l.back=0x41420000
l.clear(l.tab);l.use(l.tab)
types=(2,4,6,8)
def send(t,j,flags):
 assert l.locklist(t,j)==[]
 u.mem_write(evt,bytes(128))
 put(evt+4,1);put(evt+16,t,1);put(evt+32,0xffffffff)
 u.mem_write(evt+36,bytes([t,0,63,117,0,0]))
 put(evt+44,snd(t));put(evt+56,flags);put(evt+84,l.lst)
 u.reg_write(UC_M68K_REG_A0,evt);u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(0x40026566,0x40026e50,count=50000)
 assert u.reg_read(UC_M68K_REG_PC)==0x40026e50
for t,m in enumerate(types,1):
 call(env['select97'],snd(t),0,m)
 putfx(t,m)
 assert l.setlane(t,4,9,(m<<8)|t)
l.save()
before=tick()
owners=bytes(u.mem_read(0x80005220,0x130))
for t in range(1,5):send(t,3,0x681)
u.mem_write(l.lst,bytes(1636))
after=tick()
for t,m in enumerate(types,1):
 a=after[t-1];vals=dict(targets(m).values())
 print(m,a[10:19])
 assert a[10]==m and a[11:19]==[vals[k] for k in range(120,128)]
for t in range(1,5):send(t,4,0x7801)
changed=tick()
for i,r in enumerate(changed):assert r[11:18]==after[i][11:18] and r[18]==i+1
for t in range(1,5):send(t,5,0x681)
reset=tick()
assert all(r[10:19]==before[i][10:19] for i,r in enumerate(reset))
assert owners==bytes(u.mem_read(0x80005220,0x130))
print('PASS four BUS native IRQ insert locks, merge, next note, unchanged allocator')
