from smoke import *
import sys,local124 as after
import compare as bench
def check(m,k,n,length=96,motion=False):
 x,y=Run(new),Run(after);left,right=capture(x.x),capture(y.x)
 costs=[];sig=hashlib.sha256()
 for j in range(length):
  v=[0,114,22,119,1,36,0,109] if m==7 else None
  pars=None
  if motion:
   v=[(j//8*11+i*17)%128 for i in range(8)];v[4]=0 if m==7 else v[4]
   if m==7:v[0]=v[0]%24
   pars=[127,(j*3)%128,(j*9)%128,64,0,0,127,100,36,1]
  packet=frame(j,m,k,n=n,v=v,pars=pars,trig=j%48==1)
  a=x.go(packet);b=y.go(packet)
  count=sum(pc==0xbe8554 for pc,t in trace())
  assert count==n and not y.r(G.BLOWN_COUNT) and not y.r(G.SKIPS),(j,count,n)
  if j>=16:
   if m:assert all((y.r(0x200de000+i*256)&0xf080)==(0x6080 if m==7 else 0x6000) and y.r(0x200de008+i*256)==1 for i in range(n))
   if k:assert all(y.r(l.STATE+4*(7+32*i))==k for i in range(n))
  try:main,tracks=verify(x.x,y.x,left,right)
  except Exception:print('FAILED at',m,k,n,j);raise
  sig.update(main.tobytes());costs.append((a,b))
 c=np.array(costs)*100/P
 print('n=%2d m=%d k=%2d move=%d mean=%.2f/%.2f peak=%.2f/%.2f after0=%.2f/%.2f blocks=%d peakblock=%d exact %s'%(n,m,k,motion,*c[40:].mean(axis=0),*c.max(axis=0),*c[1:].max(axis=0),length,c[:,1].argmax(),sig.hexdigest()[:10]),flush=True)
if __name__=='__main__':
 if 'op4' in sys.argv:
  bench.old=new;bench.cand=after
  for key in ('stock','fm','serial','cenv','all','random','sweep','wave','mute','stress'):
   bench.checkpair(key,6,192)
 else:
  for n in (16,8):
   for m in (7,6,0):
    for k in (10,8,9,0):check(m,k,n,80)
  for m in (7,6):
   for k in (10,8,9):check(m,k,6,256,True)
 print('PASS')
