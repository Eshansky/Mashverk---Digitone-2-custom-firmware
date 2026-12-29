"""Reconstruct the dry HW9 tables, sample interpolation as on SHARC."""
import json,wave
from pathlib import Path
import numpy as np
from wave_layout import anchors,bases
src=Path('../benchmarks/op4/hw9')
dst=Path('../builds/HW9')
read=lambda key: np.array(json.loads((src/(key+'.json')).read_text()))
rows,opened=read('sweep'),read('open')
assert rows.shape==(128,32) and opened.shape==(8,32)
h=np.arange(1,16)
for j,amps in [(2,1/h),(3,h%2/h),(4,np.sin(np.pi*h/4)/np.sin(np.pi/4)/h)]:
 p=np.fft.rfft(opened[j])[1:16]
 rel=np.abs(p/p[0])
 print(bases[j],np.round(rel,3))
 assert np.max(np.abs(rel-abs(amps)))<.01
assert np.max(abs(rows.mean(axis=1)))<1e-5
assert np.all(np.isfinite(rows)) and np.min(np.linalg.norm(rows,axis=1))>.2
sr=48000
def clip(bank,dur):
 n=round(dur*sr);i=np.arange(n)
 pos=np.linspace(0,len(bank)-1,n)
 phase=i*261.6255653*32/sr%32
 j=pos.astype(int);k=phase.astype(int)
 def sample(t):return bank[t,k]+(bank[t,(k+1)%32]-bank[t,k])*(phase-k)
 x=sample(j)+(sample(np.minimum(j+1,len(bank)-1))-sample(j))*(pos-j)
 return x*np.clip(np.minimum(i/350,(n-1-i)/1200),0,1)
def write(name,items):
 x=np.concatenate(items);x*=.78/np.max(abs(x))
 with wave.open(str(dst/name),'wb') as f:
  f.setparams((1,2,sr,0,'NONE','NONE'));f.writeframes(np.rint(x*32767).astype('<i2').tobytes())
 print(name,len(x)/sr)
write('BASE-HW9.wav',[np.r_[clip(rows[[i]],1.3),np.zeros(9600)] for i in anchors]+[clip(rows,6)])
write('SAW-SQR-PULSE-HW9.wav',[np.r_[clip(opened[[i]],1.8),np.zeros(9600)] for i in (2,3,4)])
