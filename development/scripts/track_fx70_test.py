"""Reproduce the track FX constructor and use its own routing for both pages.
Only OS services outside the page, allocation, fonts and the test sound are supplied.
Follow the stock constructor, event handler and draw function in HW74.
"""
from pathlib import Path
import struct,sys,types,hashlib
from op4_coldfire import *
from unicorn import UC_HOOK_CODE
for a in [0x42430000,0x44640000,0x44500000,0x40290000]:
 u.mem_write(a,Path('../benchmarks/op4/hw41/%08x.bin'%a).read_bytes())
u.mem_write(0x42431a6c,b'\0')
c=0x80066000
put(c,0,128,64,2,c+32)
exec('import zlib\ndef chunk('+Path('scripts/grid25_test.py').read_text().split('def chunk(')[1].split('def init(')[0])
ps=0x80040000
exec('def pixels('+Path('scripts/preview23.py').read_text().split('def pixels(')[1].split('from collections')[0].replace('put(view+144,3)',''))
snd=kit+52
ps=0x80040000
put(ps,0x401db7fc);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
u.mem_write(0x40036692,bytes.fromhex("206f001042104e75"))
def constant(a,n):
 u.mem_write(a,b'\x20\x3c'+struct.pack('>I',n)+b'\x4e\x75')
# Unrelated constructors, services and object destructor.
for a in (0x40120270,0x40120276,0x4011c702,0x400f60a4,0x4018afc4,0x4018aa20,0x4011c650,0x4019ebb0,0x40055bba,0x4011f7e4,0x40046bfe,0x4004950a,0x4006597a):
 constant(a,0)
manager=0x44000000
constant(0x4018a97a,manager)
constant(0x40041a40,ps)
put(manager+0x4f358,ps+2048)
put(ps+2048+104,ps+2500)
constant(ps+2500,0)
u.mem_write(0x40120264,b'\x4e\x75')
heap=0x80080000
def alloc(uc,pc,length,data):
 global heap
 n=rd(uc.reg_read(UC_M68K_REG_A7)+4)
 assert n<4096,n
 uc.reg_write(UC_M68K_REG_D0,heap)
 heap+=(n+15)&~15
u.hook_add(UC_HOOK_CODE,alloc,begin=0x40120264,end=0x40120264)
stack=0x800d0000
for reg,n in [(UC_M68K_REG_A7,stack-128),(UC_M68K_REG_A6,stack),(UC_M68K_REG_A5,0x4019e6fc),(UC_M68K_REG_D6,stack-16),(UC_M68K_REG_D5,stack-40),(UC_M68K_REG_D4,stack-28),(UC_M68K_REG_D3,stack-24)]:
 u.reg_write(reg,n)
# Actual FX vector, shared pointer factory and view constructor.
u.emu_start(0x400614de,0x40061510,count=200000)
assert u.reg_read(UC_M68K_REG_PC)==0x40061510
view=rd(rd(stack-28)+12)
vt=rd(view)
print('view',hex(view),'type',hex(vt),'draw',hex(rd(vt+16)),flush=True)
assert vt==0x401e1038 and rd(view+128)-rd(view+124)==8
assert rd(0x401e2228)==0x4006f5e4
def page(index):
 call(rd(vt+128),view,index)
 return call(rd(vt+136),view)
def setval(j,x):
 call(0x40037b74,ps,j,x<<8,0,0,1,1)
 assert call(0x4006538e,view,j,ps+3500)==x<<8
def handler():
 return rd(rd(view)+16)
seen=[]
def see(uc,pc,length,data):seen.append(pc)
for pc in (0x40065a0c,env['fx69_draw'],0x4006f5e4):
 u.hook_add(UC_HOOK_CODE,see,begin=pc,end=pc)
assert page(1)==38
assert [call(rd(vt+188),view,i) for i in range(8)]==[335,337,336,340,339,0,0,333]
from pages69 import pulse
for j,row in enumerate(pulse,333):
 assert call(0x4006538e,view,j,ps+3500)==row[-1]<<8,(j,row)
assert rd(vt+16)==env['fx69_draw'] and rd(vt+8)==env['fx70_button']
def get(j):return call(0x4006538e,view,j,ps+3500)>>8
def cursor():return rd(env['pulse_cursor'])
def key(code,flags=1):
 ev=0x80091000
 put(ev+12,code,flags)
 return call(rd(vt+8),view,ev)&255
def press(code):
 assert key(code)==1
 assert key(code,0)==1
 assert call(rd(vt+136),view)==38
left,right,up,down,yes,no=13,15,11,14,10,12
seen.clear()
frame=pixels(handler())
assert seen==[env['fx69_draw']]
assert (126,30) in frame and (126,23) in frame
png('pulse-default',[frame],1,6)
assert cursor()==0
press(yes)
press(left);assert cursor()==15
press(right);assert cursor()==0
for j in range(16):
 assert cursor()==j
 x=37+j*4
 v=j%8+1
 setval(338,v)
 press(down);press(down)
 z=pixels(handler())
 assert (x,8) in z and (x,12) in z and (x,13) not in z
 assert get(338)==v
 press(up);press(up)
 assert get(338)==v
 z=pixels(handler())
 assert sum((x,y) in z for y in range(16,30))==2+(v-1)*12//7
 press(right)
assert cursor()==0
setval(335,40);setval(337,75);setval(336,66);setval(340,96)
for j in range(16):
 assert get(338)==j%8+1
 if j in [1,2,6,9,13]:press(down)
 press(right)
assert get(337)==75
press(right);press(right);press(right)
png('pulse-edit-full',[pixels(handler())],1,6)
press(no)
png('pulse',[pixels(handler())],1,6)
press(yes)
press(left);press(left);press(left)
press(left);assert cursor()==15
setval(334,5);assert cursor()==4
press(right);assert cursor()==0
press(left);assert cursor()==4
setval(334,16);assert cursor()==4
assert page(0)==16
seen.clear()
f1=pixels(handler())
digest=hashlib.sha256(bytes(u.mem_read(c+32,1024))).hexdigest()
print('FX 1',digest)
assert digest=='1e5159f0aef80644db7c53cabf9095ef76c7d723dfe760144eb068fd5d1812ac'
assert seen[-1]==0x40065a0c
def original(uc,pc,length,data):seen.append(pc);uc.emu_stop()
u.hook_add(UC_HOOK_CODE,original,begin=0x4006787c,end=0x4006787c)
def stock(code,flags=1):
 put(sp,0x80001000,view,0x80091000);put(0x8009100c,code,flags)
 u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(rd(vt+8),0x80001000,count=3000)
 assert u.reg_read(UC_M68K_REG_PC)==0x4006787c
for k in (left,right,up,down,yes,no):stock(k)
assert page(1)==38
for k in (left,right,up,down):stock(k,3)
for k in (left,right,up,down,no,16,41,46,48):stock(k)
print('TRACK FX route, arrows, length, off/restore and 8 levels PASS')
