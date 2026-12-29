"""Exercise the real SYN page call site and setter in both directions."""
from pathlib import Path
src=Path('scripts/accel65_test.py').read_text()
exec(src.split('total=0')[0])
exec('def page_step'+src.split('def page_step')[1].split('def trace')[0].replace('event(1,d,True)','event(knob+1,d,True)').replace('UC_M68K_REG_D3,0','UC_M68K_REG_D3,knob'))
select(0)
def descriptor(i):return rd(call(0x400c2418,i)+16)
choice=descriptor(200)
assert choice==descriptor(249)==descriptor(74)
tune=descriptor(238)
assert tune==descriptor(263)
count=0;events=0
def check(t,j,top,raw,desc,low=0):
 global knob,events,count
 count+=1
 knob=op.global_knobs[j] if t==6 and j<8 else j%8
 rid=oid[j];addr=snd+20+2*slots[j]
 assert rd(call(0x400c2418,rid)+4)==1
 for sign in (1,-1):
  x=low if sign>0 else top
  if desc==tune:x=16384
  val=raw(x)
  u.mem_write(addr,struct.pack('>H',0x4200+x if t==6 and j>=40 else val))
  u.mem_write(state,bytes(256));u.mem_write(ctrl,bytes(256))
  seq=[1]*6+[6]*(4*top) if desc==choice else [3]*top if desc==ref else [1,1,1,3,6,9,12,16,24,30]
  visited={x}
  for d in seq+[12,24,30,-1,-1,-1,-6,-12,-30,-24,-6,6]:
   d*=sign
   delta=tick(orig,(ctrl,knob),d,desc)
   actual=page_step(rid,d)
   assert actual==delta and u.mem_read(ctrl,256)==u.mem_read(state,256),(t,j,rid,d,actual,delta)
   events+=1
   if delta:
    x=max(low,min(top,x+(delta if desc==tune else delta>>8)))
    call(0x40037b74,ps,rid,max(0,min(32512,val+actual)),0,0,1,1)
    val=call(0x4003713c,ps,rid)
    visited.add(x)
    assert val==raw(x),(t,j,rid,d,x,delta,val,raw(x))
    if t==6 and j>=40:assert u.mem_read(addr,1)==b'B'
  if desc!=tune:assert visited==set(range(low,top+1)),(t,j,sign,visited)
for t in range(5,15):
 select(t)
 for j in range({6:48,7:22,8:32,9:40,10:32}.get(t,16)):
  if active(t,j):continue
  if (t==7 and j in (8,15)) or (t in (5,10,11,12,13,14) and not j):check(t,j,32512,lambda x:x,tune)
  elif t==6 and j>=40:check(t,j,9,lambda x:x<<8,choice)
  elif t==6:check(t,j,op.tops[j],lambda x:op.raw(j,x),choice)
  elif t==7:check(t,j,3,lambda x:wave.raw(j,x),choice)
  elif t==8:check(t,j,ch.top[j],lambda x:ch.raw(j,x),choice)
  elif t==9:check(t,j,cz.top[j],lambda x:cz.raw(j,x),choice if j in (0,1,2,3,12,13,14,15) else ref)
  elif t==10:check(t,j,west.top[j],lambda x:west.raw(j,x),choice)
  elif t==13:check(t,j,1,lambda x:dr.epraw(j,x),choice)
  else:check(t,j,3,lambda x:dr.raw(1,x),choice,int(t==5))
 print(t,count,'OK')
assert count==77
select(8)
u.mem_write(snd+20+2*slots[28],bytes(2))
for j in range(24,28):check(8,j,7,lambda x:((x*127+3)//7)<<8,choice)
print('77 controls + 4 macro selectors PASS',events)
