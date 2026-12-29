"""Offline WEST reference and LPG audition, no Digitone FX or master processing."""
import wave,math,struct
from pathlib import Path
import west_layout as sc
def render(v,note,n):
 a,w,sym,fold,bias,soft,mix,lev,ratio,fine,mw,low,fm,am,tim,mod=v[:16]
 f=min(.45,440/48000*2**((note+a-64-69)/12))
 g=min(.45,f*(ratio+1)*.25*2**((fine-64)/1200)/(64 if low else 1))
 def table(w,d):return sc.tables[w+4*sum(d>.37/h for h in (16,8,4,2))]
 c=table(w,f);m=table(mw,g)
 def lookup(t,p):
  x=p*128;i=int(x)
  return t[i]+(t[i+1]-t[i])*(x-i)
 p=q=dc=0
 for i in range(32*n):
  u=lookup(m,q)
  x=lookup(c,p+p*(1-p)*(sym-64)/16)
  z=x+(x+(bias-64)/64)*max(0,6*fold/127+u*6*(tim/127)**2)
  z=1-abs((z+1)%4-2)
  z+=z*(1-z*z)*soft/254
  x+=(z-x)*mix/127
  y=.52*(x*(1+(u-1)*am/127)*lev+u*mod)/127-dc
  dc+=y*.001
  yield max(-.95,min(.95,y))
  p=(p+max(-.48,min(.48,f*(1+u*5*(fm/127)**2))))%1
  q=(q+g)%1
if __name__=='__main__':
 import ana_layout as an
 with wave.open('../builds/HW37/WEST-LPG.wav','wb') as out:
  out.setparams((1,2,48000,0,'NONE','NONE'))
  for j,patch in enumerate([{}, {},{3:45,8:11,12:53,14:42},{3:8,8:5,12:10,13:100,14:81}]):
   v=sc.defaults.copy()
   for k,x in patch.items():v[k]=x
   for note in (48,55,63,60,67,55,51,58):
    a=b=g=0
    for i,x in enumerate(render(v,note,450)):
     if i%32==0:
      t=.62*math.exp(-i/1850)
      step=(t-g)*(.55 if t>g else .016+.09*g)/32
      k=math.tan(math.pi*an.hz((g+32*step)*127)/48000);k/=1+k
     g+=step
     d=(x-a)*k;y=a+d;a=y+d
     d=(y-b)*k;y=b+d;b=y+d
     z=y*g if j else .42*x*math.exp(-i/4100)
     out.writeframesraw(struct.pack('<h',int(30000*z*min(1,(14400-i)/150))))
