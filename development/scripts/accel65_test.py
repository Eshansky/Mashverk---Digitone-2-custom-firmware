"""Run the page's actual call target, stock step state and parameter setter."""
from pathlib import Path
exec(Path('scripts/snap55_panel.py').read_text().split('event(17,1)')[0])
for a in [0x42430000,0x44640000,0x44500000,0x40290000]:
 u.mem_write(a,Path('../benchmarks/op4/hw41/%08x.bin'%a).read_bytes())
u.mem_write(0x42431a6c,b'\0')
event(17,0)
ref=rd(call(0x400c2418,252)+16)
assert ref==0x44507e40
orig=0x4011336e
hook=rd(0x400675c0)
assert hook!=orig
state=0x80070000
ctrl=0x80071000
def tick(page,i,d,desc,fine=0):
 return (call(page,i[0],i[1],d&0xffffffff,desc,fine)+2**31)%2**32-2**31
def active(t,j):
 if t==6:return op.tops[j]==127 if j<40 else j>=44
 if t==7:return j not in (8,15,16)
 if t==8:return ch.top[j]==127
 if t==9:return cz.top[j]==127
 if t==10:return j!=0 and west.top[j]==127
 return j not in (0,8 if t==14 else 1)
total=0
for t in range(5,15):
 select(t)
 if t==8:u.mem_write(snd+20+2*slots[28],struct.pack('>H',ch.raw(28,1)))
 num=0
 for j in range({6:48,7:22,8:32,9:40,10:32}.get(t,16)):
  if not active(t,j):continue
  num+=1
  i=op.global_knobs[j] if t==6 and j<8 else j%8
  rid=oid[j];rec=call(0x400c2418,rid)
  assert rd(rec+4)==1,(t,j,rid,rd(rec+4))
  lo,hi=op.params[j][2:4] if t==6 and j<40 else (0,127)
  addr=snd+20+2*slots[j]
  x=64
  u.mem_write(state,bytes(256));u.mem_write(ctrl,bytes(256))
  for d in [1,1,1,3,6,9,12,16,24,30,30,-3,-6,-12,-12,-18,-24,-30,-30,-30,3,8,8,12,16,24,30]:
   word=(0x4200|(x^64)) if t==6 and j>=44 else x<<8
   u.mem_write(addr,struct.pack('>H',word))
   event(i+1,d,True)
   want=tick(orig,(ctrl,i),d,ref)
   u.reg_write(UC_M68K_REG_D2,rid)
   got=tick(hook,(state,i),d,rd(rec+16))
   assert want==got,(t,j,d,got,want)
   assert u.mem_read(ctrl,256)==u.mem_read(state,256)
   if got:
    target=max(lo,min(hi,x+(want>>8)))
    call(0x40037b74,ps,rid,max(0,min(32512,(x<<8)+got)),0,0,1,1)
    y=call(0x4003713c,ps,rid)
    assert y==target<<8,(t,j,rid,d,x,want,target,y)
    x=target
   total+=1
 print(t,num,'dials OK')
print('Stock steps PASS',total)
# Execute the actual page code, including descriptor copy, gain and JSR.
def page_step(rid,d,fine=0):
 event(1,d,True)
 message=0x80073000
 put(message+16,d&0xffffffff,fine<<24)
 for reg,v in [(UC_M68K_REG_D2,rid),(UC_M68K_REG_D3,0),(UC_M68K_REG_D4,message),(UC_M68K_REG_D6,message+64),(UC_M68K_REG_A2,state-148),(UC_M68K_REG_A7,sp)]:
  u.reg_write(reg,v)
 u.emu_start(0x40067572,0x400675c8,count=100000)
 assert u.reg_read(UC_M68K_REG_PC)==0x400675c8 and u.reg_read(UC_M68K_REG_A7)==sp
 return (u.reg_read(UC_M68K_REG_D0)+2**31)%2**32-2**31
def trace(t,rid,seq,rest=0,fine=0,func=0):
 select(t);event(17,func)
 rec=call(0x400c2418,rid)
 u.mem_write(state,bytes(256));u.mem_write(ctrl,bytes(256))
 for base in (state,ctrl):put(call(0x40113346,base,0)+16,rest)
 got=[]
 for d in seq:
  q=page_step(rid,d,fine)
  desc=ref if t>=5 and not fine and not func else rd(rec+16)
  want=tick(orig,(ctrl,0),d*rd(rec+(8 if fine else 4)),desc,fine)
  assert q==want,(t,rid,d,q,want)
  assert u.mem_read(state,256)==u.mem_read(ctrl,256)
  got.append(q//256)
 return got
for t,rid in [(0,252),(6,238),(6,217),(7,241),(14,dr.ids[7])]:
 print('Page',t,rid,trace(t,rid,[12]*8))
 for rest in (0,48):
  for fine,func in [(0,0),(0,1),(1,0)]:trace(t,rid,[1,1,1,6,9,12,16,24,30,-12,-12,-6,-2,-1],rest,fine,func)
print('Page path PASS')
for t in range(5,15):
 select(t)
 if t==8:u.mem_write(snd+20+2*slots[28],struct.pack('>H',ch.raw(28,1)))
 for j in range({6:48,7:22,8:32,9:40,10:32}.get(t,16)):
  if active(t,j):trace(t,oid[j],[1,1,1,3,6,12,16,24,30,-12,-12,-18,-24,-30])
print('All 177 page profiles PASS')
for t in range(4):
 select(t)
 for rid in (246,250,239,238,240,241,242,249,252):
  for fine in (0,1):trace(t,rid,[1,1,1,6,9,12,16,24,30,-12,-12,-6,-2,-1],0,fine)
print('Unmodified stock profiles PASS')
