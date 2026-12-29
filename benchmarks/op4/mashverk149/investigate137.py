from pathlib import Path
exec(Path(__file__).with_name('preview137.py').read_text())
def seen(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 args=[rd(a+4*(i+1)) for i in range(9)]
 if addr==0x40115668:
  f=bytes(u.mem_read(args[7],8)).split(b'\0')[0]; ar=args[8]
  print('draw text',args[2:4],f,hex(ar),bytes(u.mem_read(ar,12)).split(b'\0')[0] if ar>0x40000000 else None)
 else:print(hex(addr),[hex(a) for a in args[:3]])
for loc in (0x400dc02a,0x40115668,0x4006538e,0x401ce69e):u.hook_add(UC_HOOK_CODE,seen,begin=loc,end=loc)
print('id',call(0x400dc02a,90,t,0))
png('current',[draw137(1),draw137(1,dest=67)],1,5)
