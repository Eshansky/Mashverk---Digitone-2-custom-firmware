"""Single held A3, one diagnostic sweep for each machine in the on-device frame model."""
from bench115 import *
import wave
x=new();L=3000
samples=[]
for b in range(L):
 t=b/(L-1)
 f=e.frame(b,n=2,note=57)
 a=math.tau*t
 x1,y1=[int(round(63.5*(1-z))) for z in (math.cos(a),math.sin(a))]
 params=[[64,x1,y1,15,0,42,84,127,64,64,64,64,115,115,106,108],
         [64,x1,74,114,64,64,int(round(22*t)),105,118,87,89,80,65,64,57,46]]
 for i in [0,1]:
  f.header(FR.MACHINE,i,16+i)
  for j,k in enumerate(e.dr.slots[:16]):f.param(i,k,256*params[i][j])
  for k,v in {66:0,67:127,68:0,69:64,76:0,77:127,81:0,82:127,83:32,84:96,85:24,86:0,87:0,88:0,89:64,90:100,91:1,92:1,98:0}.items():f.param(i,k,v<<8)
 x.block(setup(f,b).to_bytes())
 assert not x.s.mem.r(G.SKIPMASK)
 samples.append([e.as_float(v) for v in e.allout(x)[1][:2]])
 if b%500==100:print(b,np.std(samples[-30:],axis=(0,2)),flush=True)
for name,s in zip(['VECTOR','SPECTRAL'],np.array(samples).transpose((1,0,2))):
 q=s.flatten()
 assert np.isfinite(q).all() and np.max(abs(q))>.001 and np.std(q[-6000:])>.0001
 q[:480]*=np.linspace(0,1,480);q[-2880:]*=np.linspace(1,0,2880)
 with wave.open(str(p/(name+'.wav')),'wb') as stream:
  stream.setparams((1,2,48000,0,'NONE','not compressed'))
  stream.writeframes(np.round(q/np.max(abs(q))*18500).astype('<i2').tobytes())
print('A3, two control sweeps, normalized for audition PASS')
