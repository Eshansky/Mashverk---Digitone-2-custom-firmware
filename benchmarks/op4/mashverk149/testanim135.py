from notes131 import *
from dnfw.perc import live
C=live.layout().C
def trace135(mode,inv=False,empty=False):
 x=new();put(x,0,tone())
 if not empty:put(x,127,np.concatenate([tone(),-tone()]))
 params=ly.initial[:]
 i=8 if inv else 0;other=8-i
 params[i+4]=0;params[i+6]=127;params[i+7]=mode
 params[other+3]=127;params[other+2]=31
 params[i+1]=100;params[other+1]=0
 def read(a):return float(e.as_float([x.s.mem.r(a)])[0])
 y=[];phase=[]
 for b in range(87):
  a,c,s=block(x,b,params,1,180)
  assert s==0
  base=x.s.mem.r(C['sbase'])
  y.append(read(base+(15+6*(i//8))*4))
  phase.append(read(base+(17+6*(i//8))*4))
 y=np.array(y[1:]);phase=np.array(phase[1:])
 assert y.min()>=0 and y.max()<=1
 time=np.arange(len(y))
 if mode!=11 or not empty:assert np.ptp(y)>.0001,(mode,y)
 if mode<=8:
  t=np.minimum(1,time/15) if mode<5 else (time*.032)%1
  target=[(1-t)**4,1-t,1-abs(2*t-1),t,t**4,1-t,1-abs(2*t-1),np.float64(t<.5),t][mode]
  assert np.max(abs(y-target))<1.e-5,(mode,y[:20],target[:20])
 if mode==9:assert max(abs(np.diff(y)))<.033
 if mode==10:assert len(set(np.round(y,5)))==3
 if mode==11:
  if empty:assert max(y)==0
  else:
   t=(time*.032)%1
   expected=.5+.5*np.sin(2*np.pi*t)*(1-2*31/127)
   assert np.max(abs(y-expected))<.001,(max(abs(y-expected)),y[:8],expected[:8])
 print('mode',mode,'osc',i//8+1,'empty',empty,'range',round(y.min(),3),round(y.max(),3),'max diff',round(abs(np.diff(y)).max(),4),flush=True)
for i in range(12):
 for j in [False,True]:trace135(i,j)
trace135(11,False,True);trace135(11,True,True)
print('PASS timing, random continuity, held steps, cross-table PCM in both directions and missing source')
