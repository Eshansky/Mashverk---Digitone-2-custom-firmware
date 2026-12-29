"""A/B comparison. Two identical KICK voices, bypass and Disperser, same gain."""
from bench115 import *
import wave
x=new()
out=[]
prm=[22,14,127,127,56,39,127,127]
for b in range(865):
 f=e.frame(b,n=2,note=60,trig=b==16)
 for t in (0,1):
  f.header(FR.MACHINE,t,14)
  f.sound(t,custom[14])
  for k,v in {66:0,67:127,68:0,69:64,76:0,77:127,81:0,82:127,83:32,84:96,85:24,86:0,87:0,88:0,89:64,90:100,91:1,92:1,98:0}.items():f.param(t,k,v<<8)
 f.put(298+146,0x5000|(b%8)<<9|prm[(b+7)%8])
 x.block(setup(f,b).to_bytes())
 assert not x.s.mem.r(G.SKIPMASK)
 out.append([e.as_float(z) for z in e.allout(x)[1][:2]])
arr=np.array(out).transpose((1,0,2)).reshape((2,-1))
print('peak',np.abs(arr).max(axis=1),'rms',arr.std(axis=1),'diff',np.std(arr[1]-arr[0]),flush=True)
assert np.isfinite(arr).all() and min(arr.std(axis=1))>.0001 and np.std(arr[1]-arr[0])>.0001
assert .95<arr[0].std()/arr[1].std()<1.05
arr[:,-1700:]*=np.linspace(1,0,1700)
q=np.tile(arr.ravel(),2)
with wave.open(str(p/'DISPERSER.wav'),'wb') as stream:
 stream.setparams((1,2,48000,0,'NONE','not compressed'))
 stream.writeframes(np.round(q/np.max(abs(q))*18500).astype('<i2').tobytes())
print('KICK identical parameters, dry/wet twice, common gain PASS')
