"""A held BUS changes sources without retrigger. Observe tail separately on MAIN."""
from bench135 import *
from sharc114 import capture
import hashlib
print(hashlib.sha256(local127.dsp).hexdigest())
x=setup135()
m=capture(x.x);b=0
for i,src in enumerate((0,15,0,1,0)):
    out=[]
    for j in range(48 if src==0 else 576):
        cost,_,sk=play(x,b,[18,19],source=src,width=127,srclev=0)
        b+=1
        big=m.pop()
        assert not sk and np.isfinite(big).all()
        out.append([max(abs(floats(x,0x259f68+(src<<8)))),max(abs(floats(x,0x258f68+256,64))),max(abs(big))])
        if j in (0,1,3,10,47,95,175,335,575):print('T',src+1,'block',j+1,'tap, return, MAIN peak',np.array(out[-1]),flush=True)
    print('T',src+1,'peak last 12 blocks',np.max(out[-12:],axis=0),flush=True)
    if src==0:assert min(np.max(out[-12:],axis=0))>1e-6
    else:assert np.max(out[-12:])<1e-7
print('PASS held BUS source switches between CYCLE, silent track and self')
