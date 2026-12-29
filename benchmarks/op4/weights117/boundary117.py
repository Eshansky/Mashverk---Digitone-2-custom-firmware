"""Voice budget boundary test of mixes that previously exceeded the selector budget."""
from timed117 import *
import candidate117 as fw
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
  if j in (1,48,80):f.trigger(i,masks=(34,38,40))
  f.put(298+146*i,0x5000|((j%8)<<9)|default[(j+7)%8] if fx else 0)
 return setup(f,j).to_bytes()
def run(k,op,stress,fx):
 weights=build.weights();total=op*weights[6]+(16-op)*weights[k];prev=op*weights[6]+(16-op)*build.prev[k]
 assert total<=352000
 x=Run(fw);seen=set();peak=0;tot=0;sk0=0;skfx=0;counts=[];master=capture(x.x);sig=0
 for j in range(112):
  cost=x.go(mpacket(k,op,stress,fx,j));peak=max(peak,cost)
  assert len(master)==1
  out=master.pop();assert np.isfinite(out).all() and not x.r(G.BLOWN_COUNT)
  sig=max(sig,np.max(abs(out)))
  if j>=32:tot+=cost
  if j>=16:
   assert sum((x.r(0x200de000+256*i)&0xf000)==0x5000 and x.r(0x200de008+256*i)==1 for i in range(16))==(16 if fx else 0)
  buf=np.stack([e.as_float(v) for v in e.allout(x.x)[1]])
  assert np.isfinite(buf).all()
  on=np.where(np.any(buf,axis=1))[0].tolist();seen.update(on)
  if not x.r(G.SKIPS):assert x.r(e.C['mcost'])==total,(j,total,x.r(e.C['mcost']))
  events=x.r(G.SKIPS)
  actual=sum(ip==0xbe8554 for ip,t in trace())
  if j>=2:counts.append(actual)
  if j<8:sk0=events
  else:skfx=events-sk0
  writer.writerow([k,op,int(stress),int(fx),j,prev,total,cost,round(cost*100/P,4),actual,len(on),events,x.r(G.LIMIT),x.r(G.SKIPMASK),x.r(e.C['mcost'])])
 assert sig>0
 print(k,'OP4',op,'dense',int(stress),'disp',int(fx),'mean/peak',round(tot*100/(80*P),3),round(peak*100/P,3),'peak signal',round(float(sig),3),'active min/max',min(counts),max(counts),'all seen',len(seen),'start skips',sk0,'then skips',skfx,flush=True)
print('HW117',hashlib.sha256(fw.syx.read_bytes()).hexdigest())
with open(p/'boundary.csv','w')as f:
 writer=csv.writer(f);writer.writerow('machine op4 stress disp block before after cycles load rendered active skips limit mask counted'.split())
 for k,op in [(k,op) for k in (16,17) for op in range(5,12 if k==16 else 13) if op!=8 and op!=(11 if k==16 else 12)]:
  for stress in (True,):
   for fx in (False,True):run(k,op,stress,fx)
print('Mixed scenarios recorded PASS')
