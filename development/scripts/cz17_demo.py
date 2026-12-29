"""Offline listening sketch: same patches, approximate AMP. Not a recording of Digitone."""
import numpy as np,wave,math
from pathlib import Path
import cz17_layout as z
sr=48000
buf=np.zeros(12*sr)
def line(p,i,note,n,off,mod=None):
 semi=note+p[4]-24+i*(p[5]-36+(p[6]-60)*.01)
 phase=np.arange(n)*440*2**((semi-69)/12)/sr
 if p[2]==2:i=0
 env=np.empty(n);prev=0;pos=0
 for k,j in enumerate(z.env(i)):
  target=p[j+4]/99;rate=z.live.rate_time(p[j])
  end=min(n,pos+max(1,math.ceil(abs(target-prev)*sr*rate)))
  env[pos:end]=np.linspace(prev,target,end-pos)
  prev=target;pos=end
  if p[14+i]==k+1 and pos<off:env[pos:off]=prev;pos=off
 env[pos:]=prev
 d=env*p[8+i]/127*(1-p[12+i]*.6*np.clip((semi-36)/96,0,1))
 if mod is not None:d=np.clip(d+mod*p[7]/127,0,1)
 def shape(w):
  x=phase%1;a=.5-.49*d
  if w==0:y=np.where(x<a,.5*x/a,.5+.5*(x-a)/(1-a))
  elif w==1:y=np.floor(x*2)*.5+.5*np.minimum(1,x%.5/a)
  elif w==2:y=np.minimum(1,x/(1-.95*d))
  elif w==3:y=x+np.minimum(x,1-x)*d
  elif w==4:y=x+d*(np.minimum(1,np.minimum(10*x,x/.9+4/9))-x)
  else:
   win=[1-x,1-abs(2*x-1),np.minimum(1,2*(1-x))][w-5]
   return (1-np.cos(math.tau*x*(1+15*d)))*win-1
  return -np.cos(math.tau*y)
 a,b=z.pairs[p[i]]
 return np.where(phase%2<1,shape(a),shape(b))
def voice(start,note,hold,patch):
 p=z.defaults.copy()
 for j,v in patch.items():p[j]=v
 off=round(sr*hold);n=off+7200
 a=line(p,0,note,n,off)
 b=line(p,1,note,n,off,a)
 if p[3]==1:b*=a
 x=(a*p[10]+b*p[11])*.36/127
 t=np.arange(n)
 amp=np.minimum(1,t/240)*np.minimum(1,(n-t)/7200)**2
 y=np.empty(n);dc=0
 for i,s in enumerate(x):
  y[i]=s-dc;dc+=.002*y[i]
 k=round(sr*start);buf[k:k+n]+=amp*y
for i,m in enumerate([48,55,60,63]):voice(.63*i,m,.49,{})
for i,m in enumerate([36,36,43,39,48,46,43,39]):voice(3+.34*i,m,.18,{0:5,1:0,7:90,8:103,9:60,16:99,17:76,21:6,14:2})
for i,m in enumerate([64,71,76,79,71,67]):voice(6+.43*i,m,.32,{0:3,1:1,3:1,5:19,10:38,11:95,9:107})
for i,m in enumerate([48,55,60,63]):voice(9+i*.06,m,2.4,{0:8,1:2,16:62,24:58,6:49,10:65,11:55})
assert np.isfinite(buf).all() and all(np.abs(x).max()>.1 for x in np.split(buf,4))
with wave.open('../builds/HW67/CZ-demo.wav','wb') as o:
 o.setparams((1,2,sr,0,'NONE','NONE'));o.writeframes((buf*26500/max(abs(buf))).astype('<i2').tobytes())
