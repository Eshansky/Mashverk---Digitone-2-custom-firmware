"""Offline patch audition for HW18. Approximate AMP, no stock effects."""
import ana_layout as an
from pathlib import Path
import math,wave,random,struct
import numpy as np
sr=48000
buf=np.zeros(12*sr)
patches=[{}, {0:1,3:70,4:108,5:37,6:93,7:0,8:39,9:96,10:112,13:43,16:0,17:32,18:4,19:18,26:0,29:7,30:0},
 {0:0,4:30,5:118,6:0,7:0,8:78,9:25,10:75,16:19,17:43,18:65,19:35,24:62,26:85,29:35,30:2,31:64},
 {0:1,4:87,5:47,6:26,8:51,9:105,10:95,13:36,16:2,17:62,18:12,19:24,26:27,27:4,30:0}]
def tri(ph):return 1-4*abs(ph%1-.5)
def blep(t,inc):
 if t<inc:return -(1-t/inc)**2
 if t>1-inc:return (1+(t-1)/inc)**2
 return 0
def play(preset,start,note,hold,slot):
 v=an.defaults.copy()
 for j,x in patches[preset].items():v[j]=x
 m=v[0];rng=random.Random(slot)
 attack=True;env=phase=hp=0.;div=0;z=[0.]*4
 line=[0.]*512
 start=round(start*sr);off=round(hold*sr);release=round((.13 if m else .26)*sr)
 levels=[v[4]*.56*(1.18 if m else 1)/127,v[5]*.36/127,v[6]*.33*(1.28 if m else 1)/127,v[7]*.32/127]
 res=4.3*(v[9]/127)**(2 if m else 1)
 drive=(1+v[13]*2.4/127)*(1.28 if m else 1)
 comp=.36*(1+res*.28*(1 if m else 1.65))
 for i in range(off+release):
  if i%32==0:
   if i>=off:
    if i<off+32:fall=env/(1500*an.time(v[19]))
    env=max(0,env-fall)
   elif attack:
    env=min(1.,env+(1.45 if m else 1)/(1500*an.time(v[16])));attack=env<1
   else:env+=(v[18]/127-env)*min(1,4.6*(1.4 if m else 1)/(1500*an.time(v[17])))
   t=i/sr;mod=tri(t*.05*600**(v[24]/127));drift=math.sin(math.tau*t*(.285+.0165*slot))*.22*v[29]/127*(1 if m else .45)
   pitch=note+drift+2*mod*v[27]/127
   inc=440*2**((pitch-69)/12)/sr;pw=min(.975,max(.025,.05+.45*v[3]/127+.42*v[26]/127*mod))
   cut=v[8]+(v[10]-64)*env*(1.2 if m else 1)+(note-60)*v[11]*math.log(2)/(12*math.log(900))
   g=an.coeff(max(0,min(127,cut)));rc=1/(1+res*g**4)
  edge=blep(phase,inc)
  saw=2*phase-1-edge
  pulse=2*(phase<pw)-2*pw+edge-blep((phase-pw)%1,inc)
  x=levels[0]*saw-levels[1]*pulse+levels[2]*(1-2*(div%2))+levels[3]*rng.uniform(-1,1)
  phase+=inc
  if phase>=1:phase-=1;div+=1
  x=min(1.7,max(-1.7,x*drive))
  S=(((z[0]*g+z[1])*g+z[2])*g+z[3])*(1-g)
  y=max(-1.5,min(1.5,(x-res*S)*rc))
  for j in range(4):
   delta=(y-z[j])*g;y=z[j]+delta;z[j]=max(-2,min(2,y+delta))
  y=max(-.94,min(.94,y*comp))
  if v[30]:
   line[i%512]=y;delay=298+78*tri(i/sr*(.48 if v[30]==1 else .83))
   a=int(delay);f=delay-a
   wet=line[(i-a)%512]*(1-f)+line[(i-a-1)%512]*f
   y+=(wet-y)*v[31]/127*min(1,max(0,(i-384)/128))
  amp=min(1,i/(96 if m else 600))*min(1,(off+release-i)/release)**2
  buf[start+i]+=y*amp
for i,k in enumerate([48,55,59,64]):play(0,.045*i,k,2.38,i)
for i,k in enumerate([36,36,43,39,48,46,43,39]):play(1,3+i*.35,k,.195,0)
for i,k in enumerate([53,60,64,69]):play(2,6+i*.035,k,2.4,i)
for i,k in enumerate([60,67,72,70,65,63]):play(3,9+i*.445,k,.33,0)
for part in np.split(buf,4):
 peak=max(abs(part));assert math.isfinite(peak) and peak>.01;part*=.81/peak
with wave.open('../builds/HW18/ANA-demo.wav','wb') as o:
 o.setparams((1,2,sr,0,'NONE','NONE'));o.writeframes((buf*32767).astype('<i2').tobytes())
for p in patches:
 print(' '.join(an.labels[j]+'='+str(x) for j,x in p.items()))
