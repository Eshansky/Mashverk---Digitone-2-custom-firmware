from pathlib import Path
exec(Path(__file__).with_name('filterstep140.py').read_text().split('for ft in [0,1,2')[0])
assert page(1)==13
rows=[ids()];assert rows[0][2]==410
def ff1(uc,pc,*args):
 reg=UC_M68K_REG_D0+(int.from_bytes(uc.mem_read(pc,2),"big")&7)
 uc.reg_write(reg,32-uc.reg_read(reg).bit_length())
 uc.reg_write(UC_M68K_REG_PC,pc+2)
u.hook_add(UC_HOOK_CODE,ff1,begin=0x4012009a,end=0x4012009a)
u.hook_add(UC_HOOK_CODE,ff1,begin=0x401200bc,end=0x401200bc)
for t in (-63,-25,0,20,63):
 call(0x40037b74,ps,410,((t+64)<<8)&0xffffffff,0,0,1,1)
 v=call(0x4006538e,view,410,ps+3500)&65535
 print('sent',t,'got',hex(v))
 assert v==((t+64)<<8)&65535
 show('SPR'+str(t))
 for dr in (-1,1):
  put(sym['smp_func_held'],1)
  dx=delta(0,2,dr)
  put(sym['smp_func_held'],0)
  print('snap',dr,dx)
  assert dx==((0 if t*dr<0 else dr*63)-t)*256
print('PASS signed knob and snap')
