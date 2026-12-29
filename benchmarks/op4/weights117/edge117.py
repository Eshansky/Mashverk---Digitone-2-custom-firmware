from timed117 import *
import csv
print('HW116',hashlib.sha256(hw116.syx.read_bytes()).hexdigest())
with open(p/'edge.csv','w')as fp:
 w=csv.writer(fp);w.writerow(['id','case','block','cycles','guard_limit','peak',*['cost'+str(i) for i in range(16)]])
 for k in (16,17):
  for case in ('return','cold','zero','sweep'):
   x=Run();highest=0
   for j in range(128):
    f=e.frame(j,n=16,trig=True);f.put(216,160*120)
    for t in range(16):
     f.header(FR.MACHINE,t,k);f.header(FR.NOTE,t,([93,76,108,22,127,64,36,57][(j//4+t)%8] if case!='cold' else 95)<<8)
     v=list(init[k-16])
     if k==16:
      v[4:8]=[127,126,125,124];v[8:12]=[127]*4;v[12:]=[127]*4
     else:v[3]=0;v[7:]=[127]*9
     if case=='return' and ((j//4+t)%2):v[-(4 if k==16 else 8):]=[0]*(4 if k==16 else 8)
     if case=='zero':v[-(4 if k==16 else 8):]=[0]*(4 if k==16 else 8)
     if case=='sweep':
      v[1:4]=[(j+b*t)%128 for b in (3,19,21)]
      if k==17:v[4:7]=[(j+b*t)%128 for b in (5,17,27)]
     for idx,q in zip(e.dr.slots[:16],v):f.param(t,idx,int(q*256))
    c=x.go(setup(f,j).to_bytes())
    vv=measure(x)
    assert not x.r(G.SKIPS) and len(vv)==16
    highest=max(highest,max(vv));w.writerow([k,case,j,c,x.r(G.LIMIT),max(vv),*vv])
   print(k,case,'peak',highest,flush=True)
print('Edge calibration PASS')
