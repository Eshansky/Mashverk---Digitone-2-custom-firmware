"""Paired polyphony runs from the two DSP cold starts, using identical timed inputs."""
from timed118 import *
import candidate118 as fw
import csv,sys
import build117 as build
names={16:'VECTOR',17:'SPECTRAL',18:'DUO'}
def test(k,n,case,disp,length,rows):
 a,b=Run(),Run(fw)
 ty=k if k!=18 else [16,17]*8
 c,d=capture(a.x),capture(b.x)
 data=[];seen=set();limit=0;busy=0;heard=0;armed=0;maxvoice=0
 weights=build.weights()
 for j in range(length):
  packet0=scene(ty,j,n,case,disp,0 if case=='cold' else 1)
  old=a.go(packet0);cost=b.go(packet0)
  assert old==cost,(old,cost)
  assert not a.r(G.SKIPS) and not b.r(G.SKIPS),(k,n,case,disp,j,b.r(G.SKIPS))
  measured=measure(b);assert len(measured)==n
  assert not a.r(G.BLOWN_COUNT)
  maxvoice=max(maxvoice,max(measured))
  for field in [G.TAIL,G.LIMIT,G.PERIOD,G.MARK0,G.OURS_END]:
   assert a.r(field)==b.r(field)
  main,tracks=verify(a.x,b.x,c,d)
  if j==0:
   for engine in (a,b):
    initial=[engine.raw[(ty if k!=18 else ty[i])-16] for i in range(n)]
    assert engine.peaks(n)==initial,(engine.peaks(n),initial)
    assert engine.costs(n)==[v//2 for v in initial]
  if case!='swap':
   types=[ty]*n if k!=18 else ty[:n]
   for z,w in [(a,weights),(b,weights)]:
    assert z.r(e.C['mcost'])==sum(w[i] for i in types),(z.r(e.C['mcost']),types,j)
  sounding=np.where(np.any(tracks,axis=1))[0].tolist()
  seen.update(sounding)
  if len(sounding)==n:heard+=1
  if j>=16:
   num=sum((b.r(0x200de000+256*i)&0xf000)==0x5000 and b.r(0x200de008+256*i)==1 for i in range(n))
   assert num==(n if disp else 0),(disp,j,num)
   if disp:armed+=1
  data.append(cost)
  limit=b.r(G.LIMIT);busy=(b.r(G.OURS_END)-b.r(G.MARK0))&0xffffffff
  rows.writerow([names[k],case,n,int(disp),j,cost,round(cost*100/P,5),limit,busy,len(sounding),b.r(G.SKIPS),b.r(e.C['mcost']),max(measured)])
 assert seen==set(range(n)) and heard>0,(case,n,seen,heard)
 if case in ('init','morph','cold','sparse'):assert heard>=length-3,(case,heard)
 print(names[k],case,n,'DISP' if disp else 'BYPASS',length,'mean',round(np.mean(data[32:])*100/P,3),'peak',round(max(data)*100/P,3),'maxvoice',maxvoice,'frames with all voices',heard,'live FX frames',armed,'skips 0 bit-exact PASS',flush=True)
if __name__=='__main__':
 category=sys.argv[1]
 print('HW118',hashlib.sha256(fw.syx.read_bytes()).hexdigest())
 with open(p/(category+'.csv'),'w')as f:
  rows=csv.writer(f)
  rows.writerow('machine patch voices disp block cycles load guard_limit end_voice active skips fixed peak_voice'.split())
  if category=='poly':
   for k in (16,17):
    for n in (16,8,12,1,4):
     for disp in (False,True):test(k,n,'init',disp,96,rows)
   for mode in (False,True):test(18,16,'init',mode,96,rows)
  if category=='stress':
   for k in (16,17):
    for case in ['cold','morph' if k==16 else 'sparse','roll','dense','motion']:
     for mode in (False,True):test(k,16,case,mode,128 if case!='motion' else 320,rows)
  if category=='grid':
   for k in (16,17):
    for n in [2,3,5,6,7,9,10,11,13,14,15]:
     for mode in (False,True):test(k,n,'init',mode,48,rows)
 print(category,'all tests complete PASS')
