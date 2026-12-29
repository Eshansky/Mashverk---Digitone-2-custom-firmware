from smoke import *
from pathlib import Path
import sys
if '--trial' in sys.argv:import tmp123 as new
def test(m,k,n,blocks=80,syn=6):
 z=Run(new);main=capture(z.x);rows=[];low=n;high=0;dropped=0
 for j in range(blocks):
  v=[0,114,22,119,1,36,0,109] if m==7 else None
  cost=z.go(frame(j,m,k,n=n,v=v,syn=syn,trig=j%48==1))
  seen=sum(pc==0xbe8554 for pc,stamp in trace())
  if j>=16:
   low=min(seen,low);high=max(seen,high)
   if m:
    active=sum((z.r(0x200de000+i*256)&0xf080)==(0x6080 if m==7 else 0x6000) and z.r(0x200de008+i*256)==1 for i in range(n))
    assert active==n,(m,k,j,active)
   if k:assert all(z.r(l.STATE+4*(7+32*i))==k for i in range(n))
  assert np.isfinite(main.pop()).all() and not z.r(G.BLOWN_COUNT)
  rows.append(cost)
 print(f'voices={n:2} insert={m} filter={k:2} blocks={blocks} avg={np.mean(rows[40:])*100/P:.2f}% peak={max(rows)*100/P:.2f}% skips={z.r(G.SKIPS)} render={low}..{high}',flush=True)
 return rows
if __name__=='__main__':
 for n in (8,16):
  for m,k in ((0,0),(6,0),(7,0),(0,8),(0,9),(0,10),(6,8),(7,10),(7,8)):
   test(m,k,n)
