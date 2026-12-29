"""Simulate turns E-H and use the actual HW14 ColdFire frame builder for the filter bytes."""
from op4_route_frame import *
sy=json.loads((out/'hw14/symbols.json').read_text())
put=cf.put
evt=0
v=bytearray(patch)
v[:8]=bytes([7,0,1,0,64,100,64,0])
for i in range(4):v[8+8*i:16+8*i]=bytes([1,87,64,100 if i==0 else 0,0,0,85,127])
v[40:48]=bytes(8)
for j,rec in enumerate([r[1] for r in params]+extra_ids):
 call(0x40037b74,ps,rec,raw(j,v[j]) if j<40 else v[j]<<8,0,0,1,1)
def frame():
 u.mem_write(mirror+34,bytes(u.mem_read(snd+20,202)))
 # Set the filter bytes to zero in the simulated mirror before the real hook.
 for k in range(4):u.mem_write(mirror+35+2*(40+k),b'\0')
 call(cf.rd(0x400272d6),mirror,0x10000,65535,65535,0x80030000,0x80030100,0)
 u.reg_write(cf.UC_M68K_REG_A2,mirror)
 u.reg_write(cf.UC_M68K_REG_D6,0x80060000)
 u.reg_write(cf.UC_M68K_REG_A7,cf.sp)
 u.emu_start(0x400274ba,0x400275a2,count=200000)
 assert u.reg_read(cf.UC_M68K_REG_PC)==0x400275a2
 return bytes(u.mem_read(0x80005e60+218,80))
for k in range(4):
 rid=extra_ids[4+k];idx=44+k
 for sign in [1,-1]:
  for n in (range(1,128) if sign==1 else range(126,-1,-1)):
   evt+=1
   for name,x in [('op_event',evt),('smp_knob_d',sign),('smp_knob_code',k+5)]:put(sy[name],x&0xffffffff)
   call(0x40037b74,ps,rid,n<<8,0,0,1,1)
   actual=call(0x4003713c,ps,rid)>>8
   assert actual==n,(k,n,actual)
   if n not in [0,32,64,96,127]:continue
   v[idx]=n;f=frame()
   for i,(slot,*_) in enumerate(params):
    got=struct.unpack_from('>H',f,2*(slot-25))[0]
    assert got==packed(i,v),(k,n,i,slot,got,packed(i,v))
   if k==0 and sign==-1 and n in (0,64,96):
    x=play(mem,v,2,frame=f)[0]
    print('FIX 440',n,max(map(abs,x)),flush=True)
    assert (max(map(abs,x))>.15)==(n==64)
 print('FLT','ABCD'[k],'read and frame OK',flush=True)
