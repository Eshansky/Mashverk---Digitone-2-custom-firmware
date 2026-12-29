"""Static test chord, five independent SHARC lanes, captured before the shared AMP."""
from sound142 import *
x=setup135();pitches=[-12,-5,0,3,10];acc=[];n=3600
def tap(s,ins):
 if s.pc==0xbe12bf:acc.append(floats(x,s.mem.r(C['buf'])).copy())
x.s.on_insn=tap;x.s.on_insn_pcs={0xbe12bf}
cost=[]
for j in range(n):
 b=min(j,63)
 f=e.frame(b,n=len(pitches),note=57,trig=False)
 for lane,pitch in enumerate(pitches):
  f.header(FR.MACHINE,lane,20)
  for slot,k in zip(dr.slots,[64+pitch,36,114,55,83,46,109,94]):f.param(lane,slot,k<<8)
  if j==1:f.trigger(lane,masks=(34,38))
 cost.append(x.go(setup(f,b).to_bytes())*.00015)
 assert not x.r(G.SKIPMASK) and not x.r(G.BLOWN_COUNT) and not x.r(G.SKIPS)
 if j%600==0:print(j,len(acc),flush=True)
assert (n-2)*5<=len(acc)<=5*n
a=np.array(acc,dtype=float).reshape((-1,5,32)).sum(axis=1).flatten()
assert np.isfinite(a).all() and np.std(a)>.05
for d,h in [(7300,True),(26300,False)]:
 window=np.sin(np.linspace(0,np.pi*.5,d))**2
 if h:a[:d]*=window
 else:a[-d:]*=window[::-1]
print('PASS single held chord, 5 voices',len(a),max(cost))
save('STRING-5',[a])
