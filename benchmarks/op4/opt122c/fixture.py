from timed117 import *
from patches82 import dense,patch82
import candidate119 as old
from pathlib import Path
here=Path(__file__).resolve().parent
assert old.p.name=='ui121'
src=(here.parent/'guard118/threshold118.py').read_text()
exec(src[src.index('def mpacket'):src.index("print('HW117'")])
def run(fw,k,n,fx,blocks):
 z=Run(fw); capture0=capture(z.x);rows=[];prev=0
 for j in range(blocks):
  c=z.go(mpacket(k,n,True,fx,j))
  history=trace()
  seen=sum(pc==0xbe8554 for pc,stamp in history)
  skipped=z.r(G.SKIPS)
  assert not z.r(G.BLOWN_COUNT) and np.isfinite(capture0.pop()).all()
  if j>=16:assert sum((z.r(0x200de000+256*i)&0xf000)==0x5000 and z.r(0x200de008+256*i)==1 for i in range(16))==16*fx
  rows.append((c,seen,skipped-prev));prev=skipped
 return np.array(rows)
def test(fw,k,n,fx,length=1152):
 rows=run(fw,k,n,fx,length)
 print('case',fw.p.name,k,n,fx,'blocks',length,'peak',round(rows[:,0].max()*100/P,3),'avg',round(rows[32:,0].mean()*100/P,3),'skips',rows[:,2].sum(),'missing',16*length-rows[:,1].sum(),'min',rows[:,1].min(),flush=True)
 np.savetxt(here/f'{fw.p.name}-{k}-{n}-{fx}.csv',rows,fmt='%d',delimiter=',',header='cycles,rendered,skips')
if __name__=='__main__':
 for k,n in [(17,10),(16,9)]:
  for fx in (1,0):test(old,k,n,fx)
