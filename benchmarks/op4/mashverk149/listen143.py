"""Audition models only. Same mono test note and same cutoff sweep in both cases."""
import numpy as np,wave
from pathlib import Path
p=Path(__file__).resolve().parent
with wave.open(str(p/'LOGIC.wav'),'rb') as f:
 a=np.frombuffer(f.readframes(36000),dtype='<i2').astype(float)/32768
assert len(a)==36000
def lp(shift):
 y=[];s=t=0
 for x,g in zip(a,np.tan(np.pi*2**shift*5500*0.05**np.linspace(0,1,len(a))/48000)):
  h=(x-(.56+g)*s-t)/(1+g*(.56+g));v=s+g*h;s=v+g*h;l=t+g*v;t=l+g*v;y.append(l)
 y=np.array(y);y[-2000:]*=np.linspace(1,0,2000);return y
center=lp(0)
for i,name in enumerate(('A-Cutoff','B-Pan')):
 parts=[]
 for m in (0,-1,1,-1,1):
  x=np.stack([lp(-.9*m),lp(.9*m)],1) if not i else center[:,None]*np.sqrt([1-.85*m,1+.85*m])
  parts.append(np.pad(x,((0,5600),(0,0))))
 v=np.concatenate(parts)
 with wave.open(str(p/(name+'.wav')),'wb') as f:
  f.setparams((2,2,48000,0,'NONE','not compressed'));f.writeframes(np.rint(19600*v/np.max(abs(v))).astype('<i2').tobytes())
 print(name,len(v))
