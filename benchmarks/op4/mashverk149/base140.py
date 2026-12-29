from pathlib import Path
exec(Path(__file__).with_name('filters_ui.py').read_text().split('from fx100 import filters')[0])
print('base',page(1),ids(),hex(rd(vt+188)))
from unicorn import UC_HOOK_MEM_READ
def read(uc,ac,ad,sz,v,d):
 if ad<0x41000000 and sz==4 and rd(ad) in (44,51,52,53,60): print(hex(ad),rd(ad))
h=u.hook_add(UC_HOOK_MEM_READ,read)
print(ids());u.hook_del(h)
for k in (65,75,76,77,78):print(k,call(0x400dc02a,k,1,0))
d=call(0x400c2474,13);print(hex(d),bytes(u.mem_read(d,44)).hex())
def ff1(uc,pc,*args):
 reg=UC_M68K_REG_D0+(int.from_bytes(uc.mem_read(pc,2),"big")&7)
 uc.reg_write(reg,32-uc.reg_read(reg).bit_length())
 uc.reg_write(UC_M68K_REG_PC,pc+2)
u.hook_add(UC_HOOK_CODE,ff1,begin=0x4012009a,end=0x4012009a)
u.hook_add(UC_HOOK_CODE,ff1,begin=0x401200bc,end=0x401200bc)
for j,val in [(44,0),(410,80),(51,0),(52,20),(53,94),(60,0),(50,0)]:
 call(0x40037b74,ps,j,val<<8,0,0,1,1)
 assert call(0x4006538e,view,j,ps+3500)==val<<8,(j,val)
show('base')
