from op4_coldfire import *
from unicorn import UC_HOOK_CODE
import wave_layout as w
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
view=0x80070000;c=0x80066000
put(c,0,128,64,2,c+32)
import sys
for a in [0x42430000,0x44640000,0x44500000,0x40290000]:
 f=Path('../benchmarks/op4/hw41/%08x.bin'%a)
 if f.exists():u.mem_write(a,f.read_bytes())
u.mem_write(0x42431a6c,b'\0')
ps=0x80040000
put(ps,0x401db7fc)
put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',kit+52)+b'\x4e\x75')
put(view,view+1024)
put(view+1024+180,0x4006448a)
put(view+1024+196,view+520)
u.mem_write(view+520,b'\x20\x3c'+struct.pack('>I',ps)+b'\x4e\x75')
put(view+1024+236,view+528)
u.mem_write(view+528,bytes.fromhex('70014e75'))
u.mem_write(0x40036692,bytes.fromhex("206f001042104e75"))
for addr in (0x40055bba,0x4011f7e4):
 u.mem_write(addr,bytes.fromhex('70004e75'))
put(view+1024+132,view+512)
put(view+1024+184,view+516)
u.mem_write(kit+52+222,bytes([7]))
call(sy['wr_names'])
texts=[]
params=[10,46,64,25,1,0,32,90]
stock=[45,46,47,48,50,0,98,103]
custom=[321,322,323,325,327,0,324,329]
def hook(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 def arg(i):return rd(a+4+4*i)
 if addr==view+512:uc.reg_write(UC_M68K_REG_D0,2)
 elif addr==view+544:uc.reg_write(UC_M68K_REG_D0,stock[arg(1)])
 elif addr==0x4006538e:
  u.mem_write(arg(2),bytes([int(arg(1) in locked)]))
  uc.reg_write(UC_M68K_REG_D0,(params[custom.index(arg(1))] if arg(1) in custom else params[stock.index(arg(1))] if arg(1) in stock else 0)<<8)
 elif addr==0x40115668:texts.append(bytes(u.mem_read(arg(8),10)).split(b'\0')[0])
put(view+1024+188,view+544)
put(view+1024+136,view+548)
for a in (view+548,0x40046bfe,0x4006597a):u.mem_write(a,bytes.fromhex("70004e75"))
for addr in (view+544,view+512,view+516,0x4006538e,0x4006598a):
 u.mem_write(addr,bytes.fromhex('4e75'))
 u.hook_add(UC_HOOK_CODE,hook,begin=addr,end=addr)
def pixels(fn):
 u.mem_write(c+32,bytes(1024))
 call(fn,view,c)
 return {(x,y) for x in range(128) for y in range(64) if rd(c+32+8*x+4*(y//32))&(1<<(31-y%32))}
locked=[]
u.mem_write(0x80004000,bytes.fromhex("a93c000000204e75"))
call(0x80004000)
def fmt(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7);t=bytes(u.mem_read(rd(rd(a+12)),16)).split(b"\0")[0];u.mem_write(rd(a+4),t+b"\0");uc.reg_write(UC_M68K_REG_D0,len(t))
u.mem_write(0x400005e0,bytes.fromhex("4e75"))
u.hook_add(UC_HOOK_CODE,fmt,begin=0x400005e0,end=0x400005e0)
u.reg_write(UC_M68K_REG_SR,0x2700)
def string_ctor(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 t=bytes(u.mem_read(rd(a+8),20)).split(b"\0")[0]
 q=0x80063000
 put(q,len(t),len(t),0xffffffff)
 u.mem_write(q+12,t+b"\0")
 put(rd(a+4),q+12)
 uc.reg_write(UC_M68K_REG_D0,rd(a+4))
for a in (0x401ce69e,0x401ccbee):u.mem_write(a,b"\x4e\x75")
u.hook_add(UC_HOOK_CODE,string_ctor,begin=0x401ce69e,end=0x401ce69e)
put(view+144,3)
for a in (0x4018a97a,0x4003e40e,0x4003e41a):u.mem_write(a,bytes.fromhex("70004e75"))
u.mem_write(0x400312fe,b"\x20\x3c"+struct.pack(">I",ps)+b"\x4e\x75")
from collections import deque
trace=deque(maxlen=12)
def hist(uc,addr,size,_):trace.append(hex(addr))
u.hook_add(UC_HOOK_CODE,hist)
try:z=pixels(0x4010e0b4)
except Exception:
 print(list(trace));raise
print(len(z))
def compare():
 ref=pixels(0x4006eabe)
 mod=pixels(0x4010e0b4)
 diff={p for p in ref^mod if p[1]>=27}
 print('Filter vs MOD top',len(ref),len(mod),len(diff),sorted(diff)[:6])
 assert not diff
compare()
for vals in [(0,0,0,0),(127,127,127,127),(0,48,90,40),(70,10,0,95)]:
 params[:4]=vals
 compare()
import zlib
def chunk(n,s):return struct.pack('>I',len(s))+n+s+struct.pack('>I',zlib.crc32(n+s))
data=b''.join(b'\0'+bytes(255 if (x//6,52-y//6) in z else 18 for x in range(768)) for y in range(318))
Path('../builds/HW41/checks/env.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',768,318,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))
