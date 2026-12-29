from notes131 import *
from dnfw.perc import live
def phases(bpm,shape,speed=64,N=43):
 x=new();put(x,0,tone());v=ly.initial[:]
 for j in [0,8]:v[j+1]=63;v[j+4]=speed;v[j+6]=93;v[j+7]=shape
 def read(addr):return float(e.as_float([x.s.mem.r(addr)])[0])
 for b in range(N):
  a,r,s=block(x,b,v,1,bpm)
  base=x.s.mem.r(live.layout().C['sbase'])
 a,b,position=read(base+17*4),read(base+23*4),read(0x200bf014)
 assert abs(a-b)<1e-6 and 0<=position<=1
 return a,position
for shape in range(10):
 for bpm in [60,120]:
  for speed in [0,64,127]:
   a,pos=phases(bpm,shape,speed)
   inc=1/(1.5*ly.duration(speed)) if shape<5 else bpm/90000/ly.beats[speed>>3]
   target=min(1,inc*42) if shape<5 else (inc*42)%1
   assert abs(a-target)<2e-6,(a,target,bpm,speed,shape)
   t=min(1,inc*41) if shape<5 else (inc*41)%1
   if shape!=9:
    u=[(1-t)**4,1-t,1-abs(2*t-1),t,t**4,1-t,1-abs(2*t-1),float(t<.5),t][shape]
    assert abs(pos-u*29/63)<2e-6,(shape,pos,u*29/63)
 print(shape,'osc 1+2 phase and shape PASS')
print('one-shot speeds, loop tempo, deterministic shapes and random bounds PASS')
