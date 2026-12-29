"""Compare pages drawn with the real OS GET_VALUE and a read-only control fixture.
Read all 16 values through the stock param set, including the second-page harmonics."""
from pathlib import Path
exec(Path(__file__).with_name('proof119.py').read_text().split('aa=[')[0])
from dnfw.patch.assemble import assemble
from unicorn import UC_HOOK_CODE
import random
rng=random.Random(119)
def arguments():
 for m in (16,17):
  for x in range(13):
   for pg in (0,1):
    vv={i:rng.randrange(128) for i in range(16)}
    if x<8 and m==17:vv.update({i+8:127 if i==x else 0 for i in range(8)})
    yield (m,pg,vv,0)
cases=list(arguments())
refs=[paint(*a) for a in cases]
# Restore actual GET_VALUE. The earlier fixture only sets D0 and the output
# flag at entry. Both are overwritten by the real function.
u.mem_write(0x4006538e,main[0x64f8e:0x64f90])
u.ctl_remove_cache(0x4006538e,0x40065394)
vtable=0x80074000;owner=0x80010000;select=owner+324440
put(view+104,owner);put(select,vtable+512)
put(vtable+512+104,vtable+1200);u.mem_write(vtable+1200,bytes.fromhex('70004e75'))
put(view+1024+84,vtable+1024)
u.mem_write(vtable+1024,assemble('    move.l #0x80040000,%d0\n    move.l %d0,%sp@(4)\n    jmp 0x4003713c\n',base=vtable+1024))
seen=[]
def getter(uc,pc,size,arg):
 a=uc.reg_read(UC_M68K_REG_A7)
 seen.append(rd(a+8))
u.hook_add(UC_HOOK_CODE,getter,begin=0x4003713c,end=0x4003713c)
for test,r in zip(cases,refs):
 m,pg,vv,_=test
 u.mem_write(kit+52+222,bytes([m]));call(sy['wr_names'])
 for j,s in enumerate(dr.slots[:16]):
  u.mem_write(kit+52+20+2*s,struct.pack('>H',vv[j]<<8))
 words={};locked=[];page=pg;seen.clear()
 actual=render()
 assert actual==r,(m,pg,len(actual^r),seen)
 assert set(seen)==set(dr.ids[:16]if m==17 and pg==0 else dr.ids[8*pg:8*pg+8]),seen
print('52 frames. Bit-exact with native OS GET_VALUE and original slot mapping, including 8 isolated H1-H8 on page 1 PASS')
