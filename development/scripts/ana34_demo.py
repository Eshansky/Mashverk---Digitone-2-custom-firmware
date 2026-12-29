"""Listening model for fixed ANA settings, STY -1, no LFO, drift or chorus."""
from pathlib import Path
import array,wave,math
from ana_layout import defaults
out=Path('../builds/HW34')
def clip(v,m=1):return min(m,max(-m,v))
def blep(t,dt):
 if t<dt:return -(1-t/dt)**2
 if t>1-dt:return (1+(t-1)/dt)**2
 return 0.
def weights(n):
 x=min(n/32,3)+max(n-96,0)/31
 return [max(0,1-abs(x-i)) for i in range(5)]
def render(v,note,n):
 dt=440*2**((note-69)/12)/48000
 pw=v[1]*.5/127
 ls,lp,lb,ln=[x*g/127 for x,g in zip([v[2],v[3],v[4],v[6]],[.56*1.18,.36,.33*1.28,.32])]
 if not pw:lp=0
 shape,xm,sfm,fb,fold,color,punch=v[15:]
 sw=weights(shape);cw=weights(color)
 xm=xm/127*min(1,4*min(ls,lp))
 phase=prev=lo=mid=last=dc=0.
 div=0;seed=0x2359751
 for i in range(n):
  t=(phase+.34*sfm/127*(abs((div&1)+phase-1)-.5)+.12*fb/127*prev)%1
  saw=2*t-1-blep(t,dt)
  pulse=(2 if t<pw else 0)-2*pw+blep(t,dt)-blep((t-pw)%1,dt)
  tri=1-4*abs(t-.5)
  skew=min(t*8-1,5/3-t*8/3)
  s=ls*((sw[0]+sw[1]-sw[4])*saw+.84*sw[1]*(1/3-saw*saw)+sw[2]*tri+sw[3]*skew)
  p=lp*pulse
  mix=(s-p)*(1-xm)-2.8*xm*s*p
  prev=clip(mix)
  mix+=lb*(1 if not div&1 else -1)
  for bit in (13,-17,5):seed^=(seed<<bit if bit>0 else seed>>-bit)&0xffffffff
  noise=(seed if seed<2**31 else seed-2**32)/2**31
  lo+=.022*(noise-lo);mid+=.24*(noise-mid)
  mix+=ln*((8*cw[0]+3*cw[1])*lo+1.1*cw[1]*mid+(.297*cw[1]+cw[2]+.9*cw[3]+.7*cw[4])*noise-(.4*cw[3]+.7*cw[4])*last)
  last=noise
  mix*=.46*(1+1.45*punch/127*.94**(i//32))
  if fold:mix=1-abs((mix*(1+6*fold/127)+1)%4-2)
  mix=clip(mix,.94)
  if any(v[15:20]):
   mix-=dc;dc+=.0013*mix
  yield clip(mix,.94)
  phase+=dt
  if phase>=1:phase-=1;div+=1
if __name__=='__main__':
 patches=[{}, {15:64,3:0,4:0},{15:96,16:105,1:63},{17:100,4:0},{18:38,1:85},{19:41,15:35},{6:104,20:30,2:25,3:0,4:0},{6:104,20:107,2:25,3:0,4:0},{21:106,15:38,16:28,17:43,19:12}]
 a=array.array('h')
 for p in patches:
  v=defaults.copy()
  for k,x in p.items():v[k]=x
  for note in [45,52,48,57]:
   for i,x in enumerate(render(v,note,16800)):
    a.append(int(25500*x*min(1,i/50,(16800-i)/3200)))
 with wave.open(str(out/'ANA-OSC-MOD.wav'),'wb') as f:
  f.setparams((1,2,48000,0,'NONE','NONE'));f.writeframes(a.tobytes())
