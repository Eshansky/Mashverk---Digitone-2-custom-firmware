from init68 import INIT
from op4_coldfire import *
from dnfw.waverider import coldfire as cf
from unicorn import UC_HOOK_CODE
import drum_layout as dr
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
end=rd(cf.LIST_END+2)
assert struct.unpack('>15I',u.mem_read(end-60,60))==(0,2,1,3,14,5,11,12,6,7,8,9,10,13,4)
def hook(uc,addr,size,_):
 sp=uc.reg_read(UC_M68K_REG_A7)
 def arg(i):return rd(sp+4+4*i)
 if addr==0x40031880:u.mem_write(kit+52+222,bytes([arg(2)]))
 elif addr==0x40037326:
  assert arg(1) not in wrote
  wrote[arg(1)]=arg(2)
 uc.reg_write(UC_M68K_REG_D0,0x80060000)
for a in (0x40031880,0x40037326,0x4018a97a,0x40041a40):
 u.mem_write(a,b'\x4e\x75')
 u.hook_add(UC_HOOK_CODE,hook,begin=a,end=a)
for k,t in enumerate(dr.types):
 u.mem_write(kit+52+222,bytes([6]))
 wrote={}
 call(sy['smp_machine_commit'],0,0,t,0,0)
 assert wrote=={slot:(dr.kickraw if t==14 else dr.epraw if t==13 else dr.raw)(i,INIT[t][i]) for i,slot in enumerate(dr.ids[:dr.count(t)])},(t,wrote)
 wrote.clear()
 call(sy['smp_machine_commit'],0,0,t,0,0)
 assert not wrote
 print(t,'defaults and reselect OK')
