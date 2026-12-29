"""Identical control packets, comparison against the two independent boot snapshots."""
import sys,struct,hashlib,json
from pathlib import Path
from test142 import *
from timed117 import scene,P
from patches82 import dense
import west_layout as west,chip_layout as chip
class Ref:
 p=Path(__file__).resolve().parent.parent/'wt143f'
 dsp=(p/'final7.bin').read_bytes()
root144=Path(__file__).resolve().parent
assert sha256(Ref.dsp).hexdigest()=='91638a5da220d9691019ac8427f2f9126df6f5594da87e6668c5bffb80d03ce1'
def packet144(t,b,n,fl=0,fx=0,busy=False):
 if t in [16,17]:
  r=bytearray(scene(t,b,n,'dense',False))
  for j in range(n):struct.pack_into('<H',r,2650+2*j,j//4)
  return bytes(r)
 f=e.frame(min(b,63),n=n,note=57,trig=False)
 for i in range(n):
  f.header(FR.MACHINE,i,t)
  f.header(FR.NOTE,i,(48+i%12)<<8)
  if t<4:f.sound(i,e.stock[t]);f.param(i,90,110<<8)
  elif t==15:
   f.header(52,i,100<<8);f.header(FR.LEVEL,i,100<<8);f.param(i,90,100<<8)
   for k,v in zip([32,35,36,38,40,41,42,43],[64,64,64,127,64,65,64,0]):f.param(i,k,v<<8)
  elif t in df:
   for k,v in zip(dr.slots,df[t]):f.param(i,k,v<<8)
  elif t==18:
   for k,v in zip(ly.slots,ly.initial):f.param(i,k,int(256*v))
  elif t in dr.types:
   raw={13:dr.epraw,14:dr.kickraw}.get(t,dr.raw)
   for j,(a,v) in enumerate(zip(dr.slots,dr.defaults[dr.types.index(t)])):f.param(i,a,raw(j,v))
  elif t in (8,10):
   obj={8:chip,10:west}[t]
   for j,(a,v) in enumerate(zip(obj.slots,obj.defaults)):f.param(i,a,obj.raw(j,v))
  else:
   for a,v in dense(t,b if busy else 0,i if busy else 0).items():f.param(i,a,v)
  if b in [1,16,27,39]:f.trigger(i,masks=(34,38,40))
  if fl:
   f.header(FR.FILTER,i,fl)
   for k,v in enumerate([32,47,74,64,0,0,127,100,72,1,0,127,0,0]):f.param(i,66+k,v<<8)
   if fl==7:
    for k,v in zip(peq70.slots,peq70.defaults):f.param(i,k,v<<8)
  if fx:
   pos=b%8
   a=[66,79,99,90,0,0,91,115]
   f.put(298+146*i,0xd053 if fx==1 else fx|(pos<<9)|a[(pos+7)%8])
  f.param(i,89,(19+85*(i%2))<<8)
 setup(f,min(b,63))
 for k in range(n):f.put(2650+2*k,k//4)
 return f.to_bytes()
def runner(fw):
 x=Run(fw);put(x.x,0,np.concatenate([tone(),-tone()]));put(x.x,127,tone())
 x.mem.w(e.COUNT,2)
 for j in (0,1):
  x.mem.w(e.DIR+4*j,4096)
  for h,v in enumerate((.45*np.sin(np.arange(4096)*.05*(j+1))).astype('<f4').view('<u4')):x.mem.w(e.RAM+j*1048576+4*h,int(v))
 return x
def trial(fw,t,n,fl,fx,B=44):
 x=runner(fw);cost=[];main=[];time=[];peak=0
 def tap(s,op):
  if s.pc==0x1c3082:main.append(floats(x,0x268438,64))
 x.s.on_insn=tap;x.s.on_insn_pcs={0x1c3082,0x1c1fef}
 for b in range(B):
  pkt=packet144(t,b,n,fl,fx);c=x.go(pkt)
  cost.append(c)
  assert not x.r(G.BLOWN_COUNT)
  if t>4 and not x.r(G.SKIPS):time.extend(measure(x))
 assert len(main)==B and np.isfinite(main).all(),(len(main),t,np.isfinite(main).all())
 return [round(np.mean(cost[8:])*100/P,4),round(max(cost)*100/P,4),int(x.r(G.SKIPS)),float(abs(np.array(main)).max()),sha256(np.array(main).tobytes()).hexdigest(),max(time,default=0)]
if __name__=='__main__':
 label=sys.argv[1];fw=Ref if label=='ref' else local127
 rows={}
 tests=[(t,16,0,0)for t in range(22) if t not in (4,7,19)]+[(10,12,i,0)for i in range(1,11)]+[(10,12,0,m) for m in [1,0x4000,0x5000,0x5080,0x6000,0x6080,0x7000]]+[(6,16,10,0x6000),(21,16,10,0x6080),(20,16,10,0x6000)]
 for opt in tests:
  r=trial(fw,*opt);k='-'.join(map(str,opt));rows[k]=r
  print(k,r[:4],r[4][:8],r[5],flush=True)
  (root144/(label+'144.json')).write_text(json.dumps(rows))
 print('complete',len(rows),sha256(fw.dsp).hexdigest())
