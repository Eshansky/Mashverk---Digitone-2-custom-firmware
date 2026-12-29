from bridge import *
from dnfw.perc import guard as G
p=Path(__file__).resolve().parent
assert CANDIDATE.read_bytes()==Path('../builds/HW113a/DN2-HW113a-OS1.11.syx').read_bytes()
print('HW113a',hashlib.sha256(CANDIDATE.read_bytes()).hexdigest())
source=new()
def target():
 from sharc114 import new114
 return new114()
cand=target()
rng=np.random.default_rng(239)
sizes=[8191,10003,31,32,33,63,64,65,1,67,127,999,1024,1025,2,0]
for k,x in enumerate([source,cand]):
 x.block(frame(0).to_bytes())
 x.s.mem.w(COUNT,15)
for j,n in enumerate(sizes):
 a=rng.integers(-32768,32768,n).astype('f')/32768
 for x in [source,cand]:
  x.s.mem.w(DIR+4*j,n)
  x.s.mem.w(DIR+256+4*j,1)
  for i,w in enumerate(a.view('<u4')):x.s.mem.w(RAM+j*0x100000+i*4,int(w))
views=[monitor(x) for x in [source,cand]]
trials=0
counts=[]
def ck(fr,category,idx):
 global trials
 packet=fr.to_bytes()
 for v,o in views:v.clear();o.clear()
 times=[z.block(packet) for z in [source,cand]]
 for z in (source,cand):
  assert z.s.mem.r(G.SKIPMASK)==0 and not z.s.pcstk and not z.s.loopstk
 t1,t2=([i[1:] for i in v] for v,o in views)
 assert t1==t2 and len(t1)==len(views[0][1])==len(views[1][1]),(idx,t1,t2)
 if category!='control':assert len(t1)==16
 elif len(t1)!=16 and 16 in counts[-1:]:print("active voices",idx,t1,flush=True)
 counts.append(len(t1))
 for i,(a,b) in enumerate(zip(views[0][1],views[1][1])):
  assert a[1].tobytes()==b[1].tobytes(),(category,idx,i,'raw',a[0],b[0],np.max(abs(a[1]-b[1])),a[1][:4],b[1][:4])
  assert a[2]==b[2],(category,idx,i,'phase',a[2],b[2])
  assert np.isfinite(b[1]).all()
 import candidate114
 candidate114.check(cand.s.mem,post=True)
 aa,bb=allout(source),allout(cand)
 assert aa[1:]==bb[1:],(category,idx,'final')
 trials+=1
 if idx in (0,1,2):print(category,idx,times,views[0][1][0][0],views[1][1][0][0])
 return times
def code(j,rev):return 63-j if rev else 64+j
for case in ['normal','speed','seam','pitch','fuzz','edits']:
 common=[]
 for b in range(192):
  params=[]
  for t in range(16):
   one,two=0,1;u0,u1=64,64
   if case=='speed':u0,u1=64.07,63.97
   if case=='seam':one,two=t,15-t
   if case=='pitch':u0,u1=[0,12,64,76,124,127][(t+b//5)%6],[3,60,64,103,127][(t+b//3)%5]
   if case=='fuzz':
    one,two=rng.integers(0,16,2);u0,u1=rng.uniform(0,127,2)
   mx=64 if case=='normal' or b%17>9 else [0,0,0,0,0,127,127,1,126,42][b%17]
   params.append([u0,code(one,t&1),[0,64,92,127][(t+b//7)%4],127 if t%3 else b%128,u1,code(two,t&2),mx,127 if t%3 else 0])
  if case=='edits' and b in (13,27,83):
   for z in source,cand:
    ad=DIR+256+(4 if b!=27 else 0);z.s.mem.w(ad,z.s.mem.r(ad)+1)
  trig=b%32==0 if case!='fuzz' else b%3==0
  fr=frame(1,params,16,trig=trig)
  for t in range(16):fr.param(t,65,0)
  common.append(ck(fr,case,b))
 print(case,'raw audio, phase, tracks and post-block memory bit-exact; median instructions',np.median(common,axis=0),'PASS')
print('Total',trials,'blocks,',trials*16*32,'source samples, no guard skip. PASS')
