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
  if j in (1,48,80):f.trigger(i,masks=(34,38,40))
  f.put(298+146*i,0x5000|((j%8)<<9)|default[(j+7)%8] if fx else 0)
 return setup(f,j).to_bytes()
print('HW118',hashlib.sha256(fw.syx.read_bytes()).hexdigest())
print('HW117',hashlib.sha256(hw117.syx.read_bytes()).hexdigest())
def count(x,base):
 return [x.r(PP.MNM_SCRATCH+base+i*4) for i in range(16)]
def bits(booleans):
 return sum(int(v)<<i for i,v in enumerate(booleans))
def replay(v,x,k,op,fx):
 past=0;results=[]
 for j in range(112):
  c=x.go(mpacket(k,op,True,fx,j));tr=trace()
  order=count(x,PP.ORDER_OFF)
  assert sorted(order)==list(range(16)),order
  stamps=[(ip==0xbe1037,t) for ip,t in tr if ip in (0xbe1037,0xbe8554)]
  assert sum(i for i,_ in stamps)==16
  pos=-1;done=set()
  for first,clock in stamps:
   if first:pos+=1
   else:done.add(order[pos])
  mask=bits(i not in done for i in range(16))
  s=x.r(G.SKIPS)-past;past+=s
  assert mask.bit_count()==s
  unused=bits(i>=64 for i in count(x,PP.RESTS_OFF))
  muted=bits(not c for c in count(x,PP.MNM_COSTS_OFF))
  counted=x.r(e.C['mcost'])
  assert sum(count(x,PP.MNM_COSTS_OFF))==counted
  output.writerow([v,k,op,int(fx),j,s,hex(mask),hex(unused),hex(muted),counted,c,x.r(G.LIMIT)])
  results.append((s,mask.bit_count(),(mask|muted).bit_count(),(mask&((1<<op)-1)).bit_count(),(mask>>op).bit_count(),unused.bit_count()))
 print(v,k,op,fx,'skips, missing, guard-or-unbudgeted, op4 skips, other skips, rests',np.array(results).sum(axis=0).tolist(),flush=True)
with open(p/'diagnose.csv','w') as f:
 output=csv.writer(f);output.writerow('hw machine op4 disp block skips skipped_mask rest_mask zero_weight_mask fixed cycles limit'.split())
 for k,op in [(17,11),(17,12),(16,9),(17,10)]:
  for v,im in [(117,hw117),(118,fw)]:
   for fx in (True,False):replay(v,Run(im),k,op,fx)
print('Guard dispatch masks verified PASS')
