"""Identical input words for both images. Keep muted oscillator phases running, then unmute."""
from compare116 import *
import candidate116 as fw
import random,struct
assert os.environ.get('BOOT116')
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest())
def watch(x):
 master,voice,disp=[],[],[]
 def mark(s,_):
  if s.pc==0x1c3082:master.append(e.as_float(pack.words(s.mem,0x268438,64)))
  if s.pc==0xbe12bf:
   vs=s.mem.r(e.C['sbase'])
   voice.append((s.mem.r(e.C['t']),pack.words(s.mem,vs+56,16),pack.words(s.mem,s.mem.r(e.C['buf']),32)))
  if s.pc==0xbed4be:
   # Per-voice insert state including every lattice delay and ramp.
   lane=s.I[2]
   disp.append((lane,pack.words(s.mem,lane+4*11,29)))
 x.s.on_insn=mark;x.s.on_insn_pcs={0x1c3082,0xbe12bf,0xbed4be}
 return master,voice,disp
def stream(case,count):
 rng=random.Random(116)
 a,b=new(),chosen()
 left,v1,d1=watch(a);right,v2,d2=watch(b)
 costs=[];active=set();vc=dc=0
 waves=set();gains=set();amounts=set()
 for j in range(count):
  f=e.frame(j,n=16,note=57,trig=False)
  for tr in range(16):
   t=16+(tr&1)
   n=j+tr*17
   f.header(FR.MACHINE,tr,t)
   f.header(FR.NOTE,tr,((n>>4)*11%96+12)<<8)
   if j==1 or j and (j+tr)%43==0:f.trigger(tr,masks=(34,38,40))
   if case=='sweep':
    vals=[rng.randrange(128) for _ in range(16)]
    vals[0]=rng.uniform(37,86)
    if t==16:
     vals[4:8]=[(n+m*31)&127 for m in range(4)]
     waves.update(vals[4:8])
    else:vals[8:16]=[(n+m*7)&127 for m in range(8)]
   elif case=='edges':
    vals=init[t-16][:]
    vals[0]=[64,127,0,64,64,64,23,100][(j//6+tr)%8]
    if t==16:
     vals[1:3]=[127*((n//8)%2),127*((n//16)%2)]
     vals[4:8]=[[0,42,84,127][(m+tr//2+j//16)%4] for m in range(4)]
     vals[8:12]=[0,127,64,12];vals[12:]=[127 if n%19<9 else 0]*4
    else:
     vals[3]=(n//23%2)*127;vals[4]=[0,64,127][(n//19)%3]
     vals[6]=127*(n//7%2)
     vals[8:]=[0 if (n+5*k)%27<18 else 127 for k in range(8)]
   else:
    vals=init[t-16][:]
    if t==16:vals[4:8]=[0,0,0,0]
    else:vals[8:]=[127]*8
    if (n//28)%2: vals[12 if t==16 else 8:]=[0]*(4 if t==16 else 8)
   for k,val in zip(e.dr.slots[:16],vals):f.param(tr,k,int(256*val))
   gains.update(vals[12:])
   # Restart the assembling of eight FX bytes at every whole transaction.
   r=tr*8+j//8
   prm=[r%128,(127-r)%128,r%128,((r*17)%128),127-r%128,(r*3)%128,127-r%128,r%128]
   if case=='edges':prm=[0,0,127,127,127,0,127,127] if r%2 else [127,127,0,0,0,127,0,127]
   if case=='return' and (r//4)%2:prm=default
   if not (case=='return' and r%7==2):f.put(298+146*tr,0x5000|((j%8)<<9)|prm[(j+7)%8])
   amounts.add(prm[2])
  pkt=setup(f,j).to_bytes()
  costs.append([cycles(meter(z,pkt))*.00015 for z in (a,b)])
  assert v1==v2,(case,j,'raw samples or phases',[(x[0],i) for x,y in zip(v1,v2) for i in range(3) if x[i]!=y[i]][:4])
  assert d1==d2,(case,j,'delay',len(d1),len(d2))
  vc+=len(v1);dc+=len(d1)
  v1.clear();v2.clear();d1.clear();d2.clear()
  main,tracks=verify(a,b,left,right)
  active.update(np.where(np.any(tracks,axis=1))[0].tolist())
 if case=='sweep':assert len(amounts)==len(waves)==len(gains)==128
 assert len(active)==16 and vc>count*8 and dc>count*4
 print(case,count,'pairs,',vc,'raw voice blocks,',dc,'FX states. avg',np.mean(costs,axis=0).round(3),'peak',np.max(costs,axis=0).round(3),'bit-exact PASS',flush=True)
for name in ('edges','sweep','return'):stream(name,384)
