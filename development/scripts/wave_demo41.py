from pathlib import Path
import wave
exec(Path('scripts/shift41.py').read_text().split('for x in [127')[0])
v=w.defaults.copy()
v[13]=v[17]=0
v[6]=127
captured=[]
play(mem,v,1,capture=grab)
t,q,inc,_=captured[0]
data=bytearray()
for index,(x,fund) in enumerate([(x,64) for x in (64,96,127,32,0)]+[(96,f) for f in (0,64,127)]):
 if index==5:data.extend(bytes(48000))
 dc=0
 for i in range(1,48001):
  a=i*inc;b=math.tau*a*(x-64)/(126 if x>=64 else 128)
  s=interp(t,a)*math.cos(b)-interp(q,a)*math.sin(b)+math.sin(math.tau*a)*fund/127*.53
  s-=dc;dc+=.003*s
  gain=max(0,min(i/480,1,(42000-i)/4800))
  data.extend(struct.pack('<h',round(32767*gain*max(-.94,min(.94,s*.54)))))
with wave.open('../builds/HW41/Wave.wav','wb') as f:
 f.setparams((1,2,48000,0,'NONE','NONE'))
 f.writeframes(data)
print(len(data))
