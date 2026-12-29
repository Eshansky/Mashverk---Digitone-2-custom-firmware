"""Reproduce the track FX constructor and use its own routing for both pages.
Only OS services outside the page, allocation, fonts and the test sound are supplied.
Run with 'old' for the HW69 fault or no arguments to check the HW69a candidate.
"""
from pathlib import Path
import struct,sys,types,hashlib
old='old' in sys.argv
if old:
 mod=types.ModuleType('op4_coldfire')
 source=Path('scripts/op4_coldfire.py').read_text().replace('OP4-HW69a-candidate.syx','HW69/DN2-HW69-OS1.11.syx').replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw69a/env.json')
 exec(source,mod.__dict__)
 sys.modules['op4_coldfire']=mod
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
assert rd(0x401e2228)==(env['fx69_draw'] if old else 0x4006f5e4)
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
assert [call(rd(vt+188),view,i) for i in range(8)]==list(range(333,341))
from pages69 import pulse
for j,row in enumerate(pulse,333):
 assert call(0x4006538e,view,j,ps+3500)==row[-1]<<8,(j,row)
assert rd(vt+16)==(0x40065a0c if old else env['fx69_draw'])
png('HW69-default' if old else 'HW69a-default',[pixels(handler())],1,6)
for j,x in enumerate([5,16,6,12,3,3,1,127],333):setval(j,x)
seen.clear()
frame=pixels(handler())
print('page 2',list(map(hex,seen)),len(frame),flush=True)
assert seen==([0x40065a0c] if old else [env['fx69_draw']])
png('HW69-track' if old else 'HW69a-track',[frame],1,6)
if not old:
 for k in range(16):
  x=25+k*6
  assert ((x,34) in frame)==(k%2==0)
 assert (126,30) in frame and (126,23) in frame
 for j in range(16):
  setval(337,j+1);setval(338,j%4)
  z=pixels(handler())
  assert (25+j*6,16) in z
  assert sum((25+j*6,y) in z for y in range(19,35))==1+5*(j%4)
 png('HW69a-edited',[z],1,6)
assert page(0)==16
seen.clear()
f1=pixels(handler())
print('page 1',list(map(hex,seen)),hashlib.sha256(bytes(u.mem_read(c+32,1024))).hexdigest(),flush=True)
assert seen[-1]==0x40065a0c
assert page(1)==38
print('TRACK FX route PASS')
