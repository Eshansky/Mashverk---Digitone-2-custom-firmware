"""Chord retriggers, including repeated switches to/from 16 fully active Dispersers."""
from timed117 import *
import candidate117 as fw
import csv
print('HW117',hashlib.sha256(fw.syx.read_bytes()).hexdigest())
with open(p/'sustain.csv','w') as f:
 w=csv.writer(f);w.writerow('machine block disp cycles load rendered active skips triggered active_fx'.split())
 for k in (16,17):
  x=Run(fw);master=capture(x.x);st=[];audible=0
  for j in range(3072):
   disp=int(j//768%2)
   f=e.frame(j,n=16,trig=False)
   trig=(j%192==1 or j%768==744)
   for t in range(16):
    f.header(FR.MACHINE,t,k);f.header(FR.LEVEL,t,75<<8)
    f.header(FR.NOTE,t,(41+2*t+((j//192)*7%11))<<8)
    if trig:f.trigger(t,masks=(34,38,40))
    v=init[k-16][:]
    if k==16:v[4:8]=[18,51,93,126]
    else:v[3]=0;v[7:]=[100]*9
    for a,y in zip(e.dr.slots[:16],v):f.param(t,a,y*256)
    f.put(298+146*t,0x5000|((j%8)<<9)|default[(j+7)%8] if disp else 0)
   c=x.go(setup(f,j).to_bytes());st.append(c)
   m=master.pop();assert np.isfinite(m).all() and not x.r(G.BLOWN_COUNT)
   assert not x.r(G.SKIPS) and not x.r(G.SKIPMASK) and len(measure(x))==16
   fx=sum((x.r(0x200de000+256*i)&0xf000)==0x5000 and x.r(0x200de008+256*i)==1 for i in range(16))
   if j%768>=32:assert fx==16*disp,(j,fx)
   tracks=np.stack([e.as_float(v) for v in e.allout(x.x)[1]])
   on=np.count_nonzero(np.any(tracks,axis=1))
   assert np.isfinite(tracks).all()
   audible+=int(on==16)
   w.writerow([k,j,disp,c,round(c*100/P,5),16,on,x.r(G.SKIPS),int(trig),fx])
   if j%768==767:
    print(k,'block',j,'disp',disp,'mean',round(np.mean(st[32:])*100/P,3),'peak',round(max(st)*100/P,3),'skips',x.r(G.SKIPS),'all voices nonzero',audible,flush=True);st=[]
  assert audible>3000
print('6144 blocks 16 voices FX bypass and re-entry PASS')
