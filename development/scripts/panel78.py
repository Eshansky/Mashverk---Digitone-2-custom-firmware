"""Send panel DMA button messages to the ColdFire booted from the packed build."""
import emu_boot_check as b
from pathlib import Path
import json,struct
from dnfw.firmware.load import load
from emu import panelin,device
from unicorn import UC_HOOK_CODE
from unicorn.m68k_const import UC_M68K_REG_PC,UC_M68K_REG_D2,UC_M68K_REG_D0
syx=Path('../firmware/cache/dn2.syx').resolve()
img=load(Path('../builds/OP4-HW78-candidate.syx').read_bytes()).container.find(3).unpack()
prof=b.symbols.resolve(load(syx.read_bytes()).container.find(3).unpack())
dev=device.load('../emulator/digikit-6f812e9/devices/digitone-ii.toml')
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
page=sy['live77']
holder={}
seen=[]
draws=[]
def rd(uc,a):return int.from_bytes(uc.mem_read(a,4),'big')
def watch(uc,a,n,unused):
 if a==sy['live77_draw']:
  v=rd(uc,page)
  if not draws or draws[-1]!=v:
   draws.append(v);print('paint',v,flush=True)
  return
 if a==0x4002f184:
  q=uc.reg_read(UC_M68K_REG_D0)
  if q and uc.mem_read(q,1)[0] in (0,255):
   print('UI',uc.mem_read(q,12).hex(),flush=True)
  return
 seen.append(a)
 print('visit',hex(a),'page',rd(uc,page),flush=True)
def pre(m):
 for a in (sy['live77_draw'],sy['live77_combo'],0x4005f008,0x4002916c,0x4002f184,0x4011ea6a):
  m.uc.hook_add(UC_HOOK_CODE,watch,begin=a,end=a)
m,st,stop=b.quickboot.run(str(syx),img,limit=720_000_000,machine_out=holder,pre_start=pre)
u=m.uc
print('boot',stop,hex(u.reg_read(UC_M68K_REG_PC)),rd(u,page),panelin.state(m,prof),flush=True)
def settle(n):u.emu_start(u.reg_read(UC_M68K_REG_PC),0,count=n)
def btn(code,on):
 pos=dev.wire_for(code)
 print('button',code,panelin.control_name(m,prof,code),pos,on,flush=True)
 (panelin.press if on else panelin.release)(m,prof,*pos)
 settle(1200000)
def combo():
 btn(17,1);btn(50,1);btn(50,0);btn(17,0)
 settle(13000000)
 print('PERF',rd(u,page),draws,flush=True)
combo()
assert rd(u,page)==1 and seen.count(sy['live77_combo'])==1 and 1 in draws
btn(15,1);btn(15,0);settle(8000000)
assert rd(u,page)==2
btn(25,1);btn(25,0)
assert rd(u,page+4)==65534
btn(50,1);btn(50,0);settle(8000000)
assert rd(u,page)==1
combo()
assert rd(u,page)==0 and seen.count(sy['live77_combo'])==2
assert 0x4002916c not in seen and 0x4011ea6a not in seen
print('Physical panel event path passed',draws)

