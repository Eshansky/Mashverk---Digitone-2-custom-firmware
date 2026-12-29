"""Change only p-locks while cold read is active. Prove the already streamed slot is not queued again."""
from locks133 import *
d=Both()
for k in (0,1,2,3,4,5,55,63):sample(d,k,em.fixture(113488))
for k in (1,2,100,126):wt(d,k,wav(2)[1],0)
g=Unit(d);x=new()
setup(g,{1:(15,0,127),6:(18,126,126)})
blank(g)
putlock(g,1,3,41,65)
assert pattern(g.ask)==({63,1,190},set(),{63,190})
order=[]
t=None
for j in range(15000):
 if j%30==0:
  if t is None and {63,1,190}<=set(order):
   t=j
   putlock(g,1,3,41,8)
   putlock(g,6,126,52,100,0x7801)
   assert pattern(g.ask)[0]=={63,55,190,164}
   print('same kit, new step settings after',order)
  g.tick()
  if g.status()[0]==6:break
 if g.mem(g.symbols['dirty109'],8)!=bytes(8) or g.rd(g.symbols['wt_job'])==1:
  sync(g,x.s,j&1)
  if g.rd(g.symbols['active109'])==0:
   for k in range(192):
    if k not in order and x.s.mem.r(e.DIR+k*4 if k<64 else 0x200e8c00+(k-64)*8):order.append(k)
   if t and {55,164}<=set(order):
    assert j-t<1200
    print('updated p-locks ready after',(j-t)/1500,order)
    t=0
else:raise AssertionError('stalled')
print(order)
assert len(order)==12 and t==0 and not any(d.counts())
assert g.status()[4]==4 and g.rd(g.symbols['ready_count'])==8
assert max(order.index(55),order.index(164))<order.index(5)
print('PASS live p-lock update, duplicate forward/reverse, early use, zero writes')
