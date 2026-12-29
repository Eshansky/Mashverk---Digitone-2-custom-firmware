from smoke import *
import sys
if '--trial' in sys.argv:import tmp123 as new
from pathlib import Path
from dnfw.image import bootstream as bs
def motion(m,k,n,blocks):
 z=Run(new);main=capture(z.x);cost=[];skips=[];active=[];peak=0
 for j in range(blocks):
  d=(j//8)%16
  v=([8,18,15,37,16,9,2,14,7,17,22,1,19,0,7,17][d],126,8,122,0,48,57,110) if m==7 else [76,64,45,99,4,127,8,127]
  params=[127,127 if (j//64)%2 else 52,127,64,0,0,127,100,36,1,0,0,0,0]
  b=frame(j,m,k,n=n,v=v,pars=params,trig=(j%128==1 or j%128==127))
  try:q=z.go(b)
  except AssertionError:
   print('overrun?',m,k,n,'block',j,'frames',len(cost),'skips',z.r(G.SKIPS),'peak previous',max(cost+[0])*100/P,flush=True);raise
  a=main.pop()
  assert np.isfinite(a).all()
  peak=max(peak,float(np.abs(a).max()))
  cost.append(q);active.append(sum(pc==0xbe8554 for pc,stamp in trace()));skips.append(z.r(G.SKIPS))
  if j%128==127:
   print('motion',m,k,n,j+1,'avg',round(float(np.mean(cost[32:]))*100/P,2),'peak',round(max(cost)*100/P,2),'skips',skips[-1],'blown',z.r(G.BLOWN_COUNT),'rendered',min(active[8:]),'audio',round(peak,3),flush=True)
 for a in (0x2009c400,0x2009d400,0x2009ec00,0x2009e400,0x200e7400):
  raw=bs.read_span(new.dsp,a,512)
  assert raw==b''.join(z.r(a+o).to_bytes(4,'little') for o in range(0,512,4)),hex(a)
 assert not z.r(G.BLOWN_COUNT) and not skips[-1] and min(active[8:])==n
if __name__=='__main__':
 motion(7,10,16,512)
 motion(6,8,16,256)
 motion(7,9,16,256)
