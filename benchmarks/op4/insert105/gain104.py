"""Exercise distinct real insert inputs at the same input scale and all bias limits."""
from a100 import *
from fx100 import fx
raw=np.load(TEST/'dry-voice105.npy')
assert raw.shape==(16,67200)
cfg=[a[-1] for a in fx[0][1]]
for title,p in [('default',cfg),('bright',[0,0,0,54,0,0,0,127]),('warm',[0,0,0,54,0,0,127,127]),('boost',[0,0,0,0,127,0,0,127])]:
 s=fresh()
 for j in range(16):
  render(s,[word(2,p,j)]*16,np.zeros((16,32)))
 audio_out=[]
 for j in range(1800):
  y=render(s,[word(2,p,j)]*16,raw[:,32*j:32*(j+1)])
  assert np.isfinite(y).all()
  audio_out.append(y)
 z=np.concatenate(audio_out,axis=1)
 hot=np.amax(abs(z),axis=1)
 print(title,p,'peak',float(max(hot)),'lanes over unity',np.flatnonzero(hot>1).tolist(),'#samples',int((abs(z)>1).sum()))
 print('peak by voice', [round(float(t),3) for t in hot])
print('16 captured input streams, 14 machines, 4 Tape settings, 3686400 finite samples PASS')
