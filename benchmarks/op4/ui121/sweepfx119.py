from pathlib import Path
exec(Path(__file__).with_name('ui.py').read_text().split("show('pg');press(yes)")[0])
print('SysEx',hashlib.sha256(file.read_bytes()).hexdigest())
press(yes)
for _ in range(6):press(down)
press(yes)
assert ids()==list(range(369,377)),ids()
from fx100 import fx
focus=-1
addr=0x40113558
def turning(uc,pc,size,arg):
 a=uc.reg_read(UC_M68K_REG_A7)
 assert rd(a+4)==view+148
 uc.reg_write(UC_M68K_REG_D0,int(rd(a+8)==focus))
u.mem_write(addr,b'\x4e\x75')
u.ctl_remove_cache(addr,addr+6)
u.hook_add(UC_HOOK_CODE,turning,begin=addr,end=addr)
def setfx(vals):
 for i,val in enumerate(vals):setval(369+i,val)
def snap(active=-1):
 global focus
 focus=active
 return pixels(handler())
def check(vals):
 setfx(vals)
 ref=row(snd)
 idle=snap()
 for i in range(8):
  t=snap(i);x0,y0=33+26*(i%4),27 if i<4 else 0
  diff=idle^t
  assert diff and all(abs(x-x0)<=12 and y0<=y<=y0+5 for x,y in diff),(i,vals,sorted(diff))
 assert row(snd)==ref
 return idle
def columnPixels(z):
 return [(x,y)for x,y in z if 20<=x<124 and y<54]
import json
prec=[v[3]for v in fx[2][1]]
left=check(prec)
right=check([94,90,53,42,27,25,111,77])
for v in (0,1,63,64,83,115,126,127):
 a=check([v]*8)
for i in range(8):
 current=[]
 for v in (0,127):
  vals=prec[:];vals[i]=v;setfx(vals)
  current.append(snap())
 j=i%4
 x0,x1=[(24,68),(24,68),(75,97),(100,122)][j]
 y0=27 if i<4 else 0
 diff=current[0]^current[1]
 assert diff and all(x0<=x<=x1 and y0+7<=y<=y0+23 for x,y in diff),(i,sorted(diff)[:20])
for n in range(128):
 setfx([((j*43)+n)%128 for j in range(8)])
 cold=row(snd)
 a=snap(n%8)
 assert a and cold==row(snd)
print('128 Disperser frames. Native FX2 slots, individual cursor and 8 min/max animations confined to their own areas PASS')
(y/'insert119.json').write_text(json.dumps([columnPixels(z)for z in [left,right]]))
