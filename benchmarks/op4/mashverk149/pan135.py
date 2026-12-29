from bench135 import *
from sharc114 import capture
def test(pan,wd,lev=0,amp=110):
 x=setup135();m=capture(x.x);buf=[]
 for b in range(48):
  c,v,skip=play(x,b,[18,19],width=wd,srclev=lev,srcpan=pan,amp=(90,amp<<8))
  assert skip==0
  a=m.pop().reshape(2,32)
  buf.append(np.vstack([floats(x,0x259f68,64).reshape(2,32),floats(x,0x258f68+256,64).reshape(2,32),a]))
 z=np.concatenate(buf[12:],axis=1).astype(float)
 print('pan/w/lev/amp',pan,wd,lev,amp,'pre-level, BUS, mix RMS',np.sqrt(np.mean(z*z,axis=1)).round(7),flush=True)
 return z
mono=test(64,0)
pair=test(64,127)
left=test(0,127)
right=test(127,127)
mute=test(64,127,amp=0)
assert np.any(mono[-2:]) and not np.any(mute[-2:])
assert np.max(abs(pair[-2]-pair[-1]))>.00001
assert np.allclose(pair[-2:].mean(axis=0),mono[-2:].mean(axis=0),atol=1e-6)
assert np.any(left[-2:]) and np.any(right[-2:])
print('PASS both pan extremes, stereo MAIN and sum, dry LEVEL zero, return AMP')
