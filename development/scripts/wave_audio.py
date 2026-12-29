"""Reconstruct dry oscillator playback from SHARC tables with the same linear lookup."""
import numpy as np, json, wave
from pathlib import Path
src=Path('../benchmarks/op4/hw8')
dst=Path('../builds/HW8')
rate=48000
def clip(bank,seq,duration):
 n=round(rate*duration)
 p=np.arange(n)*261.6255653/rate*32%32
 grid=np.array([np.interp(p,np.arange(33),list(row)+[row[0]]) for row in bank])
 index=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(seq)),seq)
 i=index.astype(int);a=index-i
 rows=np.arange(n)
 y=grid[i,rows]*(1-a)+grid[np.minimum(i+1,len(bank)-1),rows]*a
 y/=np.sqrt(np.mean(y*y))
 return y*np.clip(np.minimum(rows/500,(n-1-rows)/1600),0,1)
def write(name,items):
 x=np.concatenate(items);x*=.78/np.max(np.abs(x))
 with wave.open(str(dst/name),'wb') as f:
  f.setparams((1,2,rate,0,'NONE','NONE'));f.writeframes(np.rint(x*32767).astype('<i2').tobytes())
 print(name,len(x)/rate,round(np.max(np.abs(x)),3))
ab=[]
for tag in ['hw7','hw8']:
 tables=json.loads((src/('base-'+tag+'.json')).read_text())
 for i in [0,8,16]:
  ab.extend([clip(tables,[i],.9),np.zeros(4800)])
 ab.extend([clip(tables,[0,16,0],4.5),np.zeros(24000)])
 y=np.array([clip(tables,[i],1) for i in [0,8,16]])
 power=np.abs(np.fft.rfft(y))**2
 print(tag,'power above 2kHz (%)',np.round(100*power[:,2000:].sum(axis=1)/power.sum(axis=1),2))
write('BASE-HW7-HW8.wav',ab)
all8=[];s=json.loads((src/'sweep.json').read_text())
for j in range(8):
 t=[s[f'0-{j}-{v}'] for v in [0,32,64,96,127]]
 all8.extend([clip(t,[0,4],3.7),np.zeros(14400)])
write('SPEC-HW8.wav',all8)
