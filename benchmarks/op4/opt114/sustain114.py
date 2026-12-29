"""CSim capture after fresh boots. Monitor long decay, loop ends, repeated notes, sustained insert traffic."""
from meter114 import pair,meter
from master114 import make,pcm,N
from sharc114 import *
import csv
def scene(name,case,n):
 a,b=pair()
 x,y=capture(a),capture(b)
 for z in (a,b):
  m=z.s.mem
  m.w(e.COUNT,2)
  for j in (0,1):
   length=(1301 if not j else 2071) if name=='boundary' else N
   m.w(e.DIR+4*j,length)
   for i,w in enumerate(pcm[j][:length]):m.w(e.RAM+j*1048576+i*4,int(w))
 peaks=[]
 active=set()
 for i in range(720):
  tick=i%180
  # Only prime at the start. Thereafter pass the running FX control phase uninterrupted.
  def packet(z):
   if not i:return make(n,case,0,z)
   now=i if i%8!=1 or tick==1 else i+8
   if tick==1:now=1
   return make(n,case,now,z)
  buf=packet(a)
  assert buf==packet(b)
  left=meter(a,buf);right=meter(b,buf)
  assert left[1:3]==right[3:5] and right[1:3]==left[3:5]==[0,0],(name,i,left,right)
  main,tracks=verify(a,b,x,y)
  peaks.append(float(abs(main).max()))
  active.update(np.where(np.any(tracks,axis=1))[0].tolist())
  yield [name,i,*left,*right,peaks[-1]]
 print(name,'720 full blocks. Peak',max(peaks),'voices',len(active),'bit-exact',flush=True)
 assert max(peaks)>0 and len(active)==n
with open(root/'long.csv','w') as f:
 out=csv.writer(f)
 out.writerow(['case','frame']+[v+'_'+k for v in ('113a','114')for k in ('ins','old_reads','old_writes','new_reads','new_writes','ddr','l2')]+['master_abs'])
 for name,case,n in [('hybrid','setFX',16),('sampler','mix',16),('boundary','rev',16)]:
  out.writerows(scene(name,case,n))
  f.flush()
print('2160 CSim pairs and pre-clear stereo, sustained, non-silent, no skips/NaN/Inf PASS')
