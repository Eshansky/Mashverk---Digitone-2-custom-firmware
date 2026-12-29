"""Exercise the actual ColdFire slide classifier and ramp capture after a simulated stock lock write."""
from op4_coldfire import *
from unicorn import UC_HOOK_CODE
import west_layout,chip_layout,cz17_layout,wave_layout,op4_layout
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
snd=kit+52
put(0x800052a8,snd);put(0x80005308,0)
lst=0x80030000
put(lst+8,1)
put(lst+1600,0x534c0000,0x00010001)
def write_lock(uc,pc,n,c):
 uc.mem_write(0x80003af0+2*(17+slot),b'\x60\0')
 uc.reg_write(UC_M68K_REG_PC,rd(uc.reg_read(UC_M68K_REG_A7)))
 uc.reg_write(UC_M68K_REG_A7,uc.reg_read(UC_M68K_REG_A7)+4)
u.hook_add(UC_HOOK_CODE,write_lock,begin=sy['sl_apply_stock'],end=sy['sl_apply_stock'])
for i,(machine,flt,slot,want) in enumerate([(14,6,slot,int(j!=8)) for j,slot in enumerate(west_layout.slots[:16])]+[(13,6,west_layout.slots[2],1),(13,6,west_layout.slots[1],0),(10,6,66,1),(10,4,66,0),(10,6,west_layout.slots[3],1),(10,6,west_layout.slots[1],0),(9,6,cz17_layout.slots[8],1),(9,6,cz17_layout.slots[0],0),(8,6,chip_layout.slots[1],1),(8,6,chip_layout.slots[8],0),(7,6,wave_layout.slots[17],1),(7,6,wave_layout.slots[16],0),(6,6,op4_layout.params[1][0],1),(6,6,op4_layout.params[0][0],0)]):
 u.mem_write(snd+222,bytes([machine,flt]))
 put(0x4058e8d4,i+1)
 put(lst+20,slot<<16)
 put(0x8000de60+4*(17+slot),0x31000000)
 call(sy['sl_apply'],0,lst,0x800068e4)
 print(machine,flt,slot,rd(sy['sl_on'])&1,want)
 assert rd(sy['sl_on'])&1==want
print('SLIDE PASS')
