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

print('HW117',hashlib.sha256(hw117.syx.read_bytes()).hexdigest())
print('HW118',hashlib.sha256(hw118.syx.read_bytes()).hexdigest())
def stream(fw):
 x=Run(fw);out=capture(x.x)
 lost=0;missing=0
 while True:
  raw=yield
  c=x.go(raw);hist=trace()
  render=sum(ip==0xbe8554 for ip,t in hist)
  assert not x.r(G.BLOWN_COUNT) and np.isfinite(out.pop()).all()
  losses=x.r(G.SKIPS)-lost
  assert losses>=0 and render<=16 and losses<=16-render
  track=e.allout(x.x)[1]
  assert np.isfinite(np.stack([e.as_float(v) for v in track])).all()
  lost+=losses
  missing+=16-render
  activated=sum((x.r(0x200de000+256*i)&0xf000)==0x5000 and x.r(0x200de008+256*i)==1 for i in range(16))
  yield (c,render,losses,lost,missing,activated,x.r(G.LIMIT))
with open(p/'threshold.csv','w')as f:
 w=csv.writer(f);w.writerow('machine op4 disp block trigger revision cycles rendered skips cum_skips missing fx guard_limit'.split())
 for k,op in [(16,9),(17,10)]:
  for disp in (False,True):
   ab=[stream(hw117),stream(hw118)]
   totals=[[],[]];peaks=[0,0]
   for j in range(1152):
    raw=mpacket(k,op,True,disp,j)
    for ix,a in enumerate(ab):
     next(a)
     row=a.send(raw)
     w.writerow([k,op,int(disp),j,int(j%128==1),117+ix,*row])
     if j>=16:assert row[5]==16*disp
     totals[ix].append(row)
     peaks[ix]=max(peaks[ix],row[0]*100/P)
   for ver,log in enumerate(totals):
    print(k,op,disp,'HW',ver+117,'guard skips',log[-1][3],'not rendered',log[-1][4],'blocks with a skip',sum(bool(t[2]) for t in log),'hits with a skip',sum(bool(t[2]) for t in log[1::128]),'peak',round(peaks[ver],3),'min rendered',min(t[1] for t in log),flush=True)
print('Paired threshold runs PASS')
