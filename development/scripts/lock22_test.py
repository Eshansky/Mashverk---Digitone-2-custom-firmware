from op4_coldfire import *
from unicorn import UC_HOOK_CODE
import wave_layout as w
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
view=0x80070000;c=0x80066000
put(c,0,128,64,2,c+32)
put(view,view+1024)
put(view+1024+132,view+512)
put(view+1024+184,view+516)
u.mem_write(kit+52+222,bytes([7]))
call(sy['wr_names'])
texts=[]
def hook(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 def arg(i):return rd(a+4+4*i)
 if addr==view+512:uc.reg_write(UC_M68K_REG_D0,2)
 elif addr==0x4006538e:
  u.mem_write(arg(2),bytes([int(arg(1) in locked)]))
  uc.reg_write(UC_M68K_REG_D0,0x4000 if arg(1)!=327 else 256)
 elif addr==0x40115668:texts.append(bytes(u.mem_read(arg(8),10)).split(b'\0')[0])
for addr in (view+512,view+516,0x4006538e,0x40115668,0x4006598a):
 u.mem_write(addr,bytes.fromhex('4e75'))
 u.hook_add(UC_HOOK_CODE,hook,begin=addr,end=addr)
def pixels(fn):
 u.mem_write(c+32,bytes(1024))
 call(fn,view,c)
 return {(x,y) for x in range(128) for y in range(64) if rd(c+32+8*x+4*(y//32))&(1<<(31-y%32))}
locked=[]
# Full framebuffer checks in grid25_test.py
put(view+144,3)
cells=[]
def record(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 cells.append(tuple(rd(a+4*i) for i in [3,4,5]))
put(view+1024+180,view+520)
u.mem_write(view+520,bytes.fromhex('4e75'))
u.hook_add(UC_HOOK_CODE,record,begin=view+520,end=view+520)
u.mem_write(0x4011f7e4,bytes.fromhex('70004e75'))
u.mem_write(0x401157fc,bytes.fromhex('4e75'))
put(c,0,128,64,2,c+32)
z=pixels(0x4010e0b4)
print(cells,len(z))
assert cells==[(24,27,321),(24,0,327),(50,27,322),(76,27,323),(76,0,324),(102,27,325),(102,0,329)]
u.mem_write(c+32,bytes(1024))
call(0x400654ac,view,c,0,0,0,*([0x4000]*4))
ref={(x,y) for x in range(128) for y in range(64) if rd(c+32+8*x+4*(y//32))&(1<<(31-y%32))}
assert len(ref)>70 and z==ref
print("101 graph matches bit for bit")
