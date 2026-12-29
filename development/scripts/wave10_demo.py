from pathlib import Path
import numpy as np,json,wave
src=Path('../benchmarks/op4/hw10')
dst=Path('../builds/HW10')
data=json.loads((src/'osc2.json').read_text())
rows=data['rows']
def lookup(t,p):
 return np.interp((p%1)*32,np.arange(33),t+t[:1])
x=y=dc=0
check=[]
for r in rows:
 for n in range(32):
  x=np.float32(x+r['freq'])%np.float32(1)
  y=np.float32(y+np.float32(r['freq']*r['ratio']))%np.float32(1)
  u=lookup(r['a'],x)
  v=lookup(r['b'],np.float32(y*r['sync']))
  z=u+r['mix']*(v-u)-dc;dc+=.003*z;check.append(.32*z)
err=max(abs(np.array(data['pcm'])-check))
print('max SHARC sample error',err)
assert err<.0002
sr=48000
items=[]
def tone(r,duration,mix=None,sweep=False):
 n=int(sr*duration);t=np.arange(n)
 p=t*r['freq']
 u=lookup(r['a'],p)
 v=lookup(r['b'],(p*r['ratio']%1)*(np.linspace(1,8,n) if sweep else r['sync']))
 if mix is None:mix=r['mix']
 z=(u+mix*(v-u))*np.clip(np.minimum(t/500,(n-1-t)/1800),0,1)
 items.append(z)
for r in rows[:4]:tone(r,1.5)
tone(rows[0],4,sweep=True)
for mix in (0,.5,1):tone(rows[12],2,mix)
tone(rows[12],3)
tone(rows[14],3)
x=np.concatenate(items);x*=.8/np.max(abs(x))
with wave.open(str(dst/'WAVE-HW10-OSC.wav'),'wb') as f:
 f.setparams((1,2,sr,0,'NONE','NONE'));f.writeframes(np.rint(x*32767).astype('<i2').tobytes())
print('demo seconds',len(x)/sr)
