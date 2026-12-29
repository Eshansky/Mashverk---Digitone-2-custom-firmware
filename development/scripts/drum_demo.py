"""Numerical reference for the 12 models before stock AMP and FX."""
from pathlib import Path
import math,wave,struct
import drum_layout as dr
from west_layout import tables
def voice(k,t,duration=.65,seed=0x6ab42cd1):
 v=dr.defaults[k]
 _,_,dec,bend,time,edge,rat,body,nois,ndec,lp,hp,clk,cdec,drv,lev=[x/127 for x in v[:16]]
 hz,ratio,s,n=(
 [(52,1.55,1,1),(112,1.18,.7,1),(215,1.31,.45,.65),(40,1.65,2,.25)],
 [(184,1.12,1,1),(346,1.34,.19,1.6),(475,1.82,.38,.24),(1370,1.46,.24,.09)],
 [(358,1,.48,1),(358,1,3,1),(251,1.23,5,1.2),(540,.96,1.5,.1)])[k][t]
 r=ratio*(.75+rat*1.45)
 ratios=[1,r] if k!=2 else [(1+(x-1)*(edge+(.45 if j>=2 else 0)))*(r if j%2 else 1) for j,x in enumerate((1,1.49,2.073,2.819,3.713,4.217)) if t!=3 or j<2]
 p=[0]*len(ratios)
 if not k:
  pch,pdec,curv,phas,_,ctun,sat,sdec=[x/127 for x in v[16:]]
  p=[v[19]/128]*2
  tuning=220*2**(5*ctun)/48000
  fast=drive=imp=1
  tone=wood=0
 e=b=h=c=1
 lo=hi=0
 def sin(x):
  i=int(x*128);return tables[0][i]+(tables[0][i+1]-tables[0][i])*(128*x-i)
 for i in range(round(48000*duration)):
  seed^=(seed<<13)&0xffffffff;seed^=seed>>17;seed^=(seed<<5)&0xffffffff
  noise=seed/2**31-(2 if seed>=2**31 else 0)
  pitch=1+6*bend*bend*b
  click=noise
  gain=1+4*drv**2
  if not k:
   pitch=1+6*bend*bend*b*(1+curv*(b-1))+30*pch*pch*fast
   gain+=4*sat*sat*drive
   fast*=1-.125*2**(-5*pdec)
   drive*=1-.023*2**(-6*sdec)
   tone=(tone+tuning)%1
   wood=(wood+tuning*2.24)%1
   imp*=1-5*tuning
   click=[imp,sin(tone),noise,.62*sin(tone)+.38*tables[0][int(wood*128)]][v[20]]
  for j,u in enumerate(ratios):p[j]=(p[j]+min(.474,u*hz*pitch/48000))%1
  x=noise*h*nois*n*1.65
  if k==2:x+=sum(-1 if a<.5 else 1 for a in p)*.47*body*e
  else:
   z=sin(p[0])+body*sin(p[1]);z=(z+edge*(1-min(1,z*z))*z)*e
   if k==1 and t==1:
    q=(i+1)*(166-119*time)/48000
    if q<3:x*=max(.025,1-2*(q%1))
  lo+=(x-lo)*(.005+.99*lp*lp);hi+=(lo-hi)*(.005+.72*hp*hp)
  a=min(1.3,max(-1.3,(lo-hi+(z if k!=2 else 0)+click*c*clk)*gain))
  yield (a-.195*a**3)*lev*(.73,.79,.96)[k]
  e*=1-.012*2**(-8*dec)/s;b*=1-.055*2**(-6*time);h*=1-.023*2**(-8*ndec)/(s if k==2 else 1);c*=1-.11*2**(-5*cdec)
def demo():
 mix=[0.]*round(48000*16)
 def add(offset,x,gain):
  for i,sample in enumerate(x,round(48000*offset)):mix[i]+=sample*gain
 for j in range(12):add(.1+.625*j,voice(j//4,j%4),1)
 for i in range(64):
  beat=i%16;at=7.65+i*.125
  if beat in (0,6,8,11):add(at,voice(0,0,.33),.93)
  if beat in (4,12):add(at,voice(1,int(i//16)%2,.31),.82)
  if i%2==0 or beat==15:add(at,voice(2,int(beat==10),.22,0x6ab42cd1+i),.46 if beat%4 else .31)
  if i>=32 and beat in (3,7,13,14):add(at,voice(0 if beat==3 else 1,2+int(beat==14),.2),.62)
 peak=max(map(abs,mix));assert 0<peak<3
 with wave.open('../builds/HW47/HW47-Drums.wav','wb') as f:
  f.setparams((1,2,48000,0,'NONE',''))
  f.writeframes(struct.pack('<%dh'%len(mix),*(round(28000*x/peak) for x in mix)))
if __name__=='__main__':demo()
