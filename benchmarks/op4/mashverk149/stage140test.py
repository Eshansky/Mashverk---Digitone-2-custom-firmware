from bench135 import *
from spread140d import SP
from sharc114 import capture
import inspect
exec(inspect.getsource(play).replace("def play(","def test(").replace(" cost=x.go"," if msg:f.put(2570,msg)\n cost=x.go"))
for n in (1,16):
 x=setup135()
 cap=capture(x.x)
 for j in range(80):
  k=j%16
  msg=(0x0080 if k==4 else 0x4000|((k>>1)<<9)|((k&1)<<7))|(127 if 16<=j<48 and k<n else 0)
  t,v,s=test(x,j,[18]*n)
  main=cap.pop()
  if j in [14,16,20,30,32,43,48,64,78]:
   print(n,j,round(t,3),s,'ctrl',floats(x,SP,64).reshape(16,4)[:,0].round(3),'main',main.shape,'stereo',[(hex(a),round(float(np.max(abs(floats(x,a)-floats(x,a+128)))),7))for a in [0x257ee8,0x258f68,0x259f68]],flush=True)
  assert s==0 and np.isfinite(main).all()
