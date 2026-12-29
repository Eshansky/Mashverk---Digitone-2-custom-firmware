"""Voice budget boundary test of mixes that previously exceeded the selector budget."""
from timed118 import *
import candidate118 as fw
import build117 as build
from patches82 import dense
import csv
def mpacket(k,op,stress,fx,j):
 ts=[6]*op+[k]*(16-op)
 f=e.make(2,[t if t==6 else 14 for t in ts])
 for i,t in enumerate(ts):
  f.header(FR.MACHINE,i,t);f.header(FR.LEVEL,i,75<<8);f.header(FR.NOTE,i,(43+2*i)<<8)
  f.header(FR.FILTER,i,0)
  if t==6 and stress:
   for a,v in dense(6,j,i).items():f.param(i,a,v)
  if t in (16,17):
   v=init[t-16][:]
   if stress:
    if t==16:v[4:8]=[14,50,87,115]
    else:v[3]=0;v[7:]=[127]*9
   for a,y in zip(e.dr.slots[:16],v):f.param(i,a,y*256)
  if j%128==1:f.trigger(i,masks=(34,38,40))
  f.put(298+146*i,0x5000|((j%8)<<9)|default[(j+7)%8] if fx else 0)
 return setup(f,j).to_bytes()

print('HW118',hashlib.sha256(fw.syx.read_bytes()).hexdigest())
with open(p/'longmix.csv','w')as f:
 w=csv.writer(f);w.writerow('machine op4 disp block cycles load skips rendered limit'.split())
 for k,op in ((16,8),(17,9)):
  for disp in (True,False):
   x=Run(fw)
   vals=[];n=0;armed=0
   master=capture(x.x)
   for j in range(1152):
    c=x.go(mpacket(k,op,True,disp,j));vals.append(c)
    assert np.isfinite(master.pop()).all() and not x.r(G.BLOWN_COUNT)
    actual=sum(ip==0xbe8554 for ip,t in trace())
    if actual<16:n+=1
    if j>16:
     armed=sum((x.r(0x200de000+256*i)&0xf000)==0x5000 and x.r(0x200de008+256*i)==1 for i in range(16))
     assert armed==16*disp
    w.writerow([k,op,int(disp),j,c,round(c*100/P,4),x.r(G.SKIPS),actual,x.r(G.LIMIT)])
   print(k,op,disp, '1152 blocks, mean/peak',round(np.mean(vals[32:])*100/P,3),round(max(vals)*100/P,3),'skips',x.r(G.SKIPS),'affected blocks',n,flush=True)
print('Extended mix runs recorded PASS')
