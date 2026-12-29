"""Verify the FX turn resolver and local setter on all 16 tracks."""
from pathlib import Path
src=Path('scripts/editor74_live.py').read_text()
exec(src[:src.index('for t in range(16):')])
m.view=view
m.const(0x400563e2)
for t in range(16):m.settype(t,11 if t%2 else 7)
fired=[]
m.codehook(0x40037b74,lambda a:fired.append((a(0),a(1))))
def snap(t):return [call(env['ext_get'],m.sound(t),j)&65535 for j in range(20)]
def skipped(uc,pc,length,data):uc.emu_stop()
u.hook_add(UC_HOOK_CODE,skipped,begin=0x400676fa,end=0x400676fa)
def check(i,want,t):
 fired.clear()
 u.reg_write(UC_M68K_REG_D3,i)
 u.reg_write(UC_M68K_REG_A2,view)
 u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(0x400674c0,0x400674d4,count=50000)
 pc=u.reg_read(UC_M68K_REG_PC)
 assert pc==(0x400674d4 if want else 0x400676fa),(i,want,hex(pc))
 rid=u.reg_read(UC_M68K_REG_D2)
 assert rid==want,(i,rid,want)
 if rid:
  before=get(rid)
  low=pulse[rid-333][3]
  inc=1 if before==low else -1
  m.normal(rid,inc*256)
  assert get(rid)==before+inc,(rid,before,get(rid),inc)
 assert fired==([(m.ps(t),want)] if want else []),(fired,t,i,want)
for t in range(16):
 m.select(t)
 assert overview(draw())
 neighbors=[snap(j) for j in range(16) if j!=t]
 for isedit,e,h,hidden in [(False,339,333,(9,16,17,18,19)),(True,338,334,(8,14))]:
  if isedit:press(yes)
  old=snap(t)
  for i,rid in enumerate([335,337,336,340,e,0,0,h]):check(i,rid,t)
  now=snap(t)
  assert all(old[i]==now[i] for i in hidden),(t,old,now)
 # Track switches just before the first repaint must not write new E/H values.
 m.select((t+1)%16)
 check(4 if t%2 else 7,0,(t+1)%16)
 assert overview(draw())
 assert [snap(j) for j in range(16) if j!=t]==neighbors
print('256 knob lookups, 192 writes to visible parameters only, F/G idle PASS')
print('Track change before E/H turn on 16 tracks PASS')
