from smoke import *
import local124 as mod
import compare,inspect
exec(inspect.getsource(frame).replace('def frame(j,','def patched(what,j,').replace('  if trig or', '''  if what!='stock':
   for a,b in compare.series(what,j,t).items():f.param(t,a,b)
  if trig or'''))
def test(n,what,scenario,length=64,ins=7,k=10):
 z=Run(mod);audio=capture(z.x);rows=[]
 for j in range(length):
  v=[0,114,22,119,1,36,0,109] if ins==7 else None
  if scenario=='switch':
   t=j%32
   m=ins if t>=16 else 0
   filt=k if t>=16 else 0
  else:m=ins;filt=k
  if scenario=='time':v=[0 if j%16<8 else 9,126,0,127,0,125,44,120]
  trig=(j==0 or j%16==15) if scenario=='instant' else j%16==1
  pkt=patched(what,j,m,filt,n=n,v=v,trig=trig)
  try:
   cost=z.go(pkt);voice=[pc for pc,t in trace() if pc==0xbe8554]
  except AssertionError as exc:
   print(n,what,scenario,'overrun or guard at',j,str(exc)[:60],flush=True);return
  assert np.isfinite(audio.pop()).all()
  rows.append((cost*100/P,len(voice),z.r(G.SKIPS),z.r(G.BLOWN_COUNT)))
 if rows:
  a=np.array(rows)
  print('n',n,what,scenario,'m',ins,k,'peak %.2f at %d warm %.2f avg %.2f rendered %d skip %d blown %d'%(a[:,0].max(),a[:,0].argmax(),a[1:,0].max(),a[16:,0].mean(),a[:,1].min(),a[:,2].max(),a[:,3].max()),flush=True)
if __name__=='__main__':
 for s in ('instant','switch','time'):test(16,'stock',s)
 for t in ('serial','fm','wave','stress','all'):
  for n in (16,14,12):
   test(n,t,'time',96)
