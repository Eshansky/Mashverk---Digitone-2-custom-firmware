from timed117 import *
import csv
print('HW116',hashlib.sha256(hw116.syx.read_bytes()).hexdigest())
records=[]
for k in (16,17):
 for test,nt in [('init',32),('dense',120),('roll',64),('motion',256),('swap',90)]:
  x=Run(); vals=[]
  for j in range(nt):
   c=x.go(scene(k,j,16,test,test in ('dense','motion'),0 if test=='dense' else 1))
   assert not x.r(G.SKIPS) and not x.r(G.SKIPMASK),(k,j,x.r(G.SKIPS))
   vv=measure(x)
   assert len(vv)==16,(k,j,len(vv))
   if j>0 and test not in ('swap','roll'):
    assert sorted(vv)==sorted(x.r(G.COST_PERC+4*t) for t in range(16)),(j,vv,[x.r(G.COST_PERC+4*t) for t in range(16)])
   if test=='swap':vv=[v for i,v in enumerate(vv) if ((j//3+i)%2)==k-16]
   records.append([k,test,j,c,x.r(G.LIMIT),max(vv),*vv]);vals.extend(vv)
  print(k,test,len(vals),'min, mean, peak',min(vals),round(sum(vals)/len(vals),1),max(vals),'slot cost sample',vv,flush=True)
with open(p/'calibration.csv','w')as file:
 w=csv.writer(file);w.writerow(['id','case','block','cycles','guard_limit','peak',*['cost'+str(i) for i in range(16)]])
 for r in records:w.writerow(r+['']*(22-len(r)))
print('Separate cost records',len(records),'PASS')
