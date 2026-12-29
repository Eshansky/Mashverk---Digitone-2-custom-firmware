from bench135 import *
from dnfw.sampler.machines import MIX_BUF
import hashlib
print(hashlib.sha256(local127.dsp).hexdigest(),hex(MIX_BUF))
def check(width,amp=None,k=18,source=0,types=None,fx=0,fl=0,dur=64):
 x=setup135();seq=[];main=[];sk=0;peak=0
 for b in range(dur):
  c,v,mask=play(x,b,types or [k,19],source,width,fl,fx,srclev=0,amp=amp)
  a=floats(x,0x258f68+256,64).reshape(2,32)
  seq.append(a);main.append(floats(x,MIX_BUF,64).reshape(2,32))
  sk|=mask;peak=max(peak,c)
 assert sk==0
 out=np.concatenate(seq[16:],axis=1);m=np.concatenate(main[16:],axis=1)
 assert np.isfinite(out).all() and np.isfinite(m).all()
 rms=lambda a: np.round(np.sqrt(np.mean(a.astype(float)**2,axis=1)),7)
 print('WID',width,'AMP',amp,'source',k,source,'FX',fx,'FLTR',fl,'rms',rms(out),'mix',rms(m),'peak %',round(peak,2),flush=True)
 return out,m
flat,m0=check(0)
wide,m1=check(127)
zero,mz=check(127,(90,0))
slow,ms=check(127,(81,127<<8))
assert np.max(abs(flat))>1e-5
assert np.max(abs(flat[0]-flat[1]))<1e-7
assert np.max(abs(wide.mean(axis=0)-flat[0]))<1e-6
assert np.max(abs(zero))<1e-8
assert np.max(abs(slow))<np.max(abs(wide))*.2
balance=20*np.log10(np.linalg.norm(wide[0])/np.linalg.norm(wide[1]))
print('channel balance dB',balance)
assert abs(balance)<.2
if np.any(m1):
 assert np.max(abs(m1[0]-m1[1]))>1e-6 and np.max(abs(mz))<1.e-6
for k in (0,6,7,10,14,16,17):
 w,m=check(90,k=k)
for fl,fx in ((0,0x6000),(10,0x6080),(8,0x5000)):
 y,m=check(127,fl=fl,fx=fx)
 assert not np.allclose(y,wide) and np.any(y)
print('PASS stereo, AMP, level, mix, inserts')
