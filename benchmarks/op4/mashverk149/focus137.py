from pathlib import Path
exec(Path(__file__).with_name('preview137.py').read_text())
mem={}
def seen(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 args=[rd(a+4*(i+1)) for i in range(11)]
 if addr==0x40115668:
  f=bytes(u.mem_read(args[7],8)).split(b'\0')[0]; ar=args[8]
  print('draw text',args[2:4],f,hex(ar),bytes(u.mem_read(ar,12)).split(b'\0')[0] if ar>0x40000000 else None)
 elif addr==0x4006448a:print('cell',args[2:])
 elif addr==0x401ce69e:
  print('ctor',hex(args[1]),bytes(u.mem_read(args[1],12)).split(b'\0')[0])
 else: print(' @',hex(addr),hex(rd(a)),[hex(a) for a in args[:4]])
for loc in (0x4006448a,0x40115668,0x401ce69e,0x40055bba,0x4011f7e4,0x40036692,0x4003e40e,0x4003e41a,0x4018a97a):u.hook_add(UC_HOOK_CODE,seen,begin=loc,end=loc)
s=draw137(1,lock=ids[:4]);png('p137',[s],1,5)
