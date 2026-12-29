from pathlib import Path
exec(Path('scripts/snap55_panel.py').read_text().split('event(17,1)')[0])
select(6)
mirror=0x800068e4
put(0x800052a8,snd)
u.mem_write(0x80004000,bytes.fromhex('a93c000000204e75'))
call(0x80004000)
def frame(fraction=None):
 u.mem_write(mirror+34,bytes(u.mem_read(snd+20,202)))
 if fraction is not None:u.mem_write(mirror+95,bytes([fraction]))
 call(rd(0x400272d6),mirror,0x10000,65535,65535,0x80030000,0x80030100,0)
 u.reg_write(UC_M68K_REG_A2,mirror)
 u.reg_write(UC_M68K_REG_D6,0x80060000)
 u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(0x400274ba,0x400275aa,count=200000)
 assert u.reg_read(UC_M68K_REG_PC)==0x400275aa
 return bytes(u.mem_read(0x80005e60+218,80))
for wave in range(10):
 u.mem_write(snd+80,bytes([0,wave]))
 for d in [1,-1,127,-127]:
  for n in range(127 if abs(d)==1 else 64):
   event(6,d,True)
   call(0x40037b74,ps,oid[5],0x7f00 if d>0 else 0,0,0,1,1)
   level=min(127,(n+1)*(1 if abs(d)==1 else 2))
   expect=bytes([level if d>0 else 127-level,wave])
   assert bytes(u.mem_read(snd+80,2))==expect,(wave,d,n,u.mem_read(snd+80,2),expect)
   if wave==0 or n in [0,30,63]:
    f=frame()
    assert f[10:12]==expect,(wave,d,n,f[10:12],expect)
 print('wave',wave,'OK',flush=True)
