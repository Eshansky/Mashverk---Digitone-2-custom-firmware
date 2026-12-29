"""Differential checks at natural and forced heads, with distinct data per lane."""
from smoke import *
import candidate124 as final
import inspect
print(hashlib.sha256(final.syx.read_bytes()).hexdigest())
print(inspect.getsource(verify))
root=0x200de000
def pair():
 x,y=Run(new),Run(final)
 return x,y,capture(x.x),capture(y.x)
def poke(z,t,k,v):z.mem.w(root+256*t+4*k,v)
def get(z,t,k):return z.r(root+256*t+4*k)
def check(pkt,items,n):
 x,y,a,b=items
 x.go(pkt);cost=y.go(pkt)
 assert not y.r(G.BLOWN_COUNT) and not y.r(G.SKIPS)
 v=verify(x.x,y.x,a,b)
 for t in range(n):
  for k in range(19,37):
   assert get(x,t,k)==get(y,t,k),(t,k,get(x,t,k),get(y,t,k))
 return cost
def forced():
 q=pair();x,y=q[:2];n=4
 for j in range(14):check(frame(j,7,10,n=n,v=[0,86,40,110,0,76,0,127]),q,n)
 for z in x,y:
  for t in range(n):
   address=get(z,t,30)
   assert address==0x84800000+t*0x40000,(hex(address),t)
   for idx in list(range(256))+list(range(65400,65536)):
    z.mem.w(address+4*idx,int(np.float32(.23*np.sin(idx*1.03+t)).view('u4')))
 calls=0
 for cursor,valid in [(64,64),(64,65536),(0,0),(0,65536),(65504,65504),(65504,65536)]:
  for i in range(0,13):
   # Skip slot 7 in each commit cycle. Hold the test delay between writes.
   for t in range(n):
    a,b=[(48+4*i,96-4*i),(68,88),(65532,48+4*i),(80,80)][t]
    for z in x,y:
     for k,v in [(22,cursor),(23,valid),(24,b),(11,(a//4)&127),(15,a//512)]:poke(z,t,k,v)
   check(frame(16,7,10,n=n),q,n)
   for t in range(n):
    address=get(x,t,30)+4*cursor
    assert all(x.r(address+4*j)==y.r(address+4*j)for j in range(32))
    assert get(y,t,22)==(cursor+32)%65536
   calls+=n
 print('DUB heads',calls,'states, writes, audio exact PASS')
def long():
 q=pair();x,y=q[:2];high=0;last=0;wraps=0
 for j in range(2120):
  v=[(j//8)%13,120,15,127,0,57,84,108]
  high=max(high,check(frame(j,7,10,n=2,v=v,trig=j%60==1),q,2))
  at=get(y,0,22);wraps+=int(at<last);last=at
  if not j%512:print('continuous',j,at,flush=True)
 assert wraps==1
 for t in range(2):
  a=get(y,t,30)
  assert all(x.r(a+4*i)==y.r(a+4*i)for i in range(65536))
 print('2120 blocks 2 ring buffers 131072 words and output exact PASS')
if __name__=='__main__':forced();long()
