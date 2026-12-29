"""Measure a 16 track kit with the new synths sharing the renderer with pre-existing voices."""
from compare116 import *
import candidate116 as fw
import csv
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest())
def mixed(case):
 a,b=new(),chosen()
 for z in (a,b):
  wr(z,e.COUNT,2)
  for j in (0,1):
   wr(z,e.DIR+4*j,N)
   for i,w in enumerate(pcm[j]):wr(z,e.RAM+j*1048576+i*4,int(w))
 key=[14,11,12,5,6,7,8,9,10,13,15,0,16,17,16,17]
 x,y=capture(a),capture(b)
 peak=0.;seen=set();cost=[]
 # Guard L1/L2 boundaries and seed the released staging area. This
 # memory must never be consulted by either optimized synth.
 guard={}
 for lo,hi in [(0x2e5248,0x2e5260),(0x2e52f0,0x2e5300),(0x2e5380,0x2e5400),(0x200e9000,0x200e9080)]:
  for adr in range(lo,hi,4):
   assert b.s.mem.r(adr)==0
   guard[adr]=0x3f124567^(adr&0x7fffff)
   wr(b,adr,guard[adr])
 rows=[]
 for j in range(640):
  ty=key if case=='stable' else key[-(j//80):]+key[:-(j//80)]
  f=e.make(2,[k if k<15 else 14 for k in ty])
  for t,k in enumerate(ty):
   f.header(FR.MACHINE,t,k);f.header(FR.LEVEL,t,100<<8)
   f.header(FR.NOTE,t,(44+((j//64+3*t)%25))<<8)
   if k in (16,17):
    prm=init[k-16][:]
    prm[1]=((j//2)+t*7)%128;prm[2]=(127-j//4)%128
    for slot,val in zip(e.dr.slots[:16],prm):f.param(t,slot,val*256)
   elif k==15:
    for slot,val in zip(e.dr.slots[:8],[64,65,64,127,64,66,64,127]):f.param(t,slot,val*256)
   if j%80==1 or t<3 and j%20==1:f.trigger(t,masks=(34,38,40))
   mode=(t+(0 if case=='stable' else j//40))%8
   word=0
   if mode==4:word=0xff53
   if mode in (0,1,2,3,5,6):
    tag,arr={5:(0x4000,[91,88,42,57,80,20,64,127]),6:(0x7000,[1,33,64,28,0,1,100,127])}.get(mode,(0x5000,default))
    word=tag|((j%8)<<9)|arr[(j+7)%8]
   f.put(298+146*t,word)
  buf=setup(f,j).to_bytes()
  l=meter(a,buf);r=meter(b,buf)
  main,tracks=verify(a,b,x,y)
  assert all(b.s.mem.r(adr)==val for adr,val in guard.items())
  seen.update(np.where(np.any(tracks,axis=1))[0].tolist())
  peak=max(peak,float(np.max(abs(main))))
  c=np.array([cycles(l),cycles(r)])*.00015
  cost.append(c);rows.append([case,j,*c])
 assert len(seen)==16 and peak>0 and np.mean(cost,axis=0)[0]>np.mean(cost,axis=0)[1]
 print(case,'640 pairs, 16 active tracks, isolated scratch, peak signal',peak,'avg',np.mean(cost,axis=0).round(3),'peak',np.max(cost,axis=0).round(3),'PASS',flush=True)
 return rows
with (home/'mix.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['scene','block','pct115','pct116'])
 for case in ('stable','switches'):w.writerows(mixed(case))
