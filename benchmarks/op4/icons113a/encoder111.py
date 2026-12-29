from lab107 import *
src=Path('scripts/panel48.py').read_text().split('total=0')[0].replace("Path('../benchmarks/op4/hw41/symbols.json')","(y/'cf/hw41/symbols.json')")
exec(src)
ty=15;slots=dr.slots;oid=dr.ids
for addr in (0x42430000,0x44640000,0x44500000,0x40290000):
 u.mem_write(addr,(y/'fresh'/('%08x.bin'%addr)).read_bytes())
u.mem_write(0x42431a6c,b'\0')
u.mem_write(snd+222,b'\x0f');call(sy['wr_names'])
assert call(0x400c24d2,15)==2
view=0x80072000;state=view+148
msg=0x80073000
def readval(j):return call(0x4003713c,ps,oid[j])
def writeval(j,x):
 u.mem_write(snd+20+2*slots[j],struct.pack('>H',x))
def reader(uc,pc,size,arg):
 global calls
 a=uc.reg_read(UC_M68K_REG_A7)
 assert rd(a+4)==view
 rid=rd(a+8)
 assert rid in (oid[1],oid[5])
 uc.mem_write(rd(a+12),bytes([int(lock is not None)]))
 uc.reg_write(UC_M68K_REG_D0,lock if lock is not None else int.from_bytes(uc.mem_read(snd+20+2*slots[oid.index(rid)],2),'big'))
 calls+=1
u.mem_write(0x4006538e,bytes.fromhex('4e75'));u.hook_add(UC_HOOK_CODE,reader,begin=0x4006538e,end=0x4006538e)
lock=None;calls=0
rows=[]
for pg in range(2):
 ptr=call(0x400c24ee,15,pg)
 rows.append([rd(ptr+8+k*4) for k in range(8)])
print('TWIN pages',rows)
assert rows==[[207,212,212,252,253,254,254,255],[257,0,0,245,260,261,258,256]]
def delta(page,k,d,fine=0):
 rid=rows[page][k]
 event(k+1,d,True)
 put(msg+16,d&0xffffffff,fine<<24)
 for reg,v in [(UC_M68K_REG_D2,rid),(UC_M68K_REG_D3,k),(UC_M68K_REG_D4,msg),(UC_M68K_REG_D6,msg+64),(UC_M68K_REG_A2,view),(UC_M68K_REG_A7,sp)]:
  u.reg_write(reg,v)
 u.emu_start(0x40067572,0x400675c8,count=100000)
 assert u.reg_read(UC_M68K_REG_PC)==0x400675c8 and u.reg_read(UC_M68K_REG_A7)==sp
 return (u.reg_read(UC_M68K_REG_D0)+2**31)%2**32-2**31
def turn111(page,k,d,fine=0):
 rid=rows[page][k]
 j=oid.index(rid)
 x=readval(j) if lock is None else lock
 q=delta(page,k,d,fine)
 if j in (1,5):assert 0<=x+q<=32512,(page,k,x,d,q)
 if lock is not None:return x+q
 if q:call(0x40037b74,ps,rid,max(0,min(32512,x+q)),0,0,1,1)
 return readval(j)
for x in [0,1,60,63,64,65,125,127]:
 writeval(1,x<<8)
 print('B',x,[delta(0,1,d)//256 for d in (-30,-1,1,30)], 'C',[delta(0,2,d)//256 for d in (-30,-1,1,30)])
assert calls==64,calls
for k in (1,5):
 for x in range(128):
  rev=x<64;n=64-x if rev else x-63
  for c0 in (k,k+1):
   for d in (-30,-3,-1,1,3,30):
    writeval(k,x<<8)
    out=turn111(0,c0,d)
    goal=max(1,min(64,n+max(-3,min(3,d)))) if c0==k else n
    back=rev if c0==k else d>0
    assert out==(64-goal if back else goal+63)<<8,(k,c0,x,d,out,goal,back)
print('3072 encoder changes via native page, GET_VALUE fixture, real setter and getter, all slot, direction and boundary cases PASS')
for shift in (0,1):
 event(17,shift)
 for k in (1,5):
  for z in range(128):
   for push in (0,1):
    writeval(k,z<<8)
    for d in (-1,1,-30,30):
     n=64-z if z<64 else z-63
     q=delta(0,k,d,push)
     target=max(1,min(64,n+min(3,max(-3,d))))
     assert (z<<8)+q==(64-target if z<64 else target+63)<<8,(k,z,d,push,shift,q)
     q=delta(0,k+1,d,push)
     assert (z<<8)+q==(64-n if d>0 else 63+n)<<8
event(17,0)
print('Both directions and all slots, normal, fast, pressed and FUNC, no x4 or wrap PASS')
