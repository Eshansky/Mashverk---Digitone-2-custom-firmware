"""HW71+ track isolation. Actual parameter-page and kit lookup code.
The harness supplies the current model, track holders, UI flags and event sinks."""
from pathlib import Path
import struct,sys,types,hashlib,os
from unicorn import UC_HOOK_CODE
fwversion=os.environ.get('AUDIT','74')
source=Path('scripts/op4_coldfire.py').read_text()
if fwversion=='71':
 source=source.replace('OP4-HW74-candidate.syx','HW71/DN2-HW71-OS1.11.syx')
else:source=source.replace('OP4-HW74-candidate.syx','OP4-HW'+fwversion+'-candidate.syx')
cf=types.ModuleType('op4_coldfire')
exec(source,cf.__dict__)
sys.modules['op4_coldfire']=cf
from inspect71 import *
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
print('HW'+fwversion,hashlib.sha256(Path(source.split("fw=load(Path('")[1].split("'")[0]).read_bytes()).hexdigest())
def half(a,v):u.mem_write(a,struct.pack('>H',v))
def word(a):return int.from_bytes(u.mem_read(a,2),'big')
def const(a,v=0):u.mem_write(a,b'\x20\x3c'+struct.pack('>I',v)+b'\x4e\x75')
def sound(t):return kit+52+1163*t
def cell(t,k):return sound(t)+20+2*k
def settype(t,n,f=0):u.mem_write(sound(t)+222,bytes([n,f]))
def select(t):
 u.mem_write(0x42431a6c,bytes([t]));put(curr+8,t);call(sy['wr_names'])
def slot(rid):return call(0x400dbcc4,rid)
def pageids(p):return [rd(p+8+4*k) for k in range(8)]
def syn(n,k):return pageids(call(0x400c24ee,n,k))
def filt(n):return pageids(call(0x400c24b0,n))
def common(n):return pageids(call(0x400c2474,n))
def rowinfo(rid):return [rd(0x468fffcc+60*rid+off) for off in (0,4,8,12)]
def codehook(addr,f):
 def cb(uc,pc,length,data):
  a=uc.reg_read(UC_M68K_REG_A7)
  f(lambda i:rd(a+i*4+4))
 u.hook_add(UC_HOOK_CODE,cb,begin=addr,end=addr)
owner=0x44000000
model=owner+244
curr=owner+0x8000
vt=owner+0x10000
view=0x80062000
sv=0x401d49a0
fv=0x401e20b4
def ps(t):return model+15468+20*t
def param(rid,t):return call(0x40041a40,owner,rid,t)
def target(t,rid,k):return call(rd(rd(view)+112),view,t,rid,k)
def actual(k):return call(rd(rd(view)+188),view,k)
def setup(vt1=sv,index=0):
 put(view,vt1)
 put(view+104,owner,0,0,owner+48,model,view+2048,view+2056)
 put(view+144,index)
 put(view+2048,12,13)
def renderpage(n):put(view+144,n)
def turnall(rid,i,delta,mask):
 half(kit+23772,mask)
 call(rd(rd(view)+92),view,rid,i,delta&0xffffffff)
def normal(rid,delta):
 call(rd(rd(view)+88),view,rid,delta&0xffffffff,0,view+1500)
def event(code,value,knob=False):
 item=0x80060000
 data=struct.pack('>B3xIII',int(knob),code,(value&255)<<24 if knob else value,0)
 u.mem_write(item,data)
 assert call(sy['smp_ui_pop'],item)==item
def diag():
 print('last',hex(u.reg_read(UC_M68K_REG_PC)),[hex(u.reg_read(r)) for r in (UC_M68K_REG_D0,UC_M68K_REG_D2,UC_M68K_REG_A0,UC_M68K_REG_A2)])
 print([hex(rd(u.reg_read(UC_M68K_REG_A7)+k*4)) for k in range(14)])
const(0x4018a97a,owner)
put(owner+48,vt);put(vt+40,vt+100);const(vt+100,curr)
put(model,vt);put(vt+52,vt+120);const(vt+120,kit)
u.mem_write(0x40001928,bytes.fromhex('202f00044e75'))
for a0 in (0x40055bba,0x401cdd94,0x401ccbee,0x4002585a,0x4003f1ae,0x400379dc,0x4011f7e4):
 const(a0)
for t in range(16):
 holder=model+108+960*t
 v=vt+256+128*t
 put(holder,v);put(v+40,v+80);const(v+80,sound(t));put(v+16,v+96);const(v+96)
 put(ps(t),0x401db7fc,holder,0,0,holder)
 undo=0x80071000+1024*t
 put(0x405cd2a4+12*t,undo,undo,undo+1024)
settype(0,11);settype(1,7)
setup()
select(0)
if __name__=='__main__':
 try:
  def state():return [word(cell(t,k)) for t,k in [(0,43),(1,43),(1,42)]]
  for t in range(16):assert param(256,t)==ps(t)
  for t in range(2):
   for j in range(25,65):half(cell(t,j),64<<8)
  print('initial SNARE BODY, WAVE TUN, WAVE FUND',state())
  print('page',actual(7),'mapped',target(1,256,7))
  for j in [0,1]:
   select(j)
   print('actual track',j,'type',call(0x4003134e,model,j),'page1 H',actual(7),'page2 A',syn([11,7][j],1)[0])
  select(0)
  event(8,3,True)
  normal(256,256);print('ordinary',state())
  turnall(256,7,256,1);print('TRK mask 1',state())
  turnall(256,7,256,3);print('TRK mask 3',state())
 except:diag();raise
