from smoke import *
import sys
def profile(mod,m=7,k=10,n=16):
 z=Run(mod); costs=[]
 for j in range(90):
  v=[0,114,22,119,1,36,0,109] if m==7 else None
  prev=z.s.icount
  c=z.go(frame(j,m,k,n=n,v=v,trig=j%48==1))
  proc=sum(measure(z))
  costs.append(c)
  if j<10 or j in (16,24,31,32,47,48,49,50,55,63,79,80):
   print('%02d %6d %5.2f%% op4=%6d rest=%6d exec=%6d ddr=%6d L2=%6d'%(j,c,c*100/P,proc,c-proc,z.s.icount-prev,tc.lib.hits114(4)*9,tc.lib.hits114(5)*18//5))
   if j==1:print('trace',[(hex(x),t-(j+1)*P)for x,t in trace()][:8],[(hex(x),t-(j+1)*P)for x,t in trace()][-5:])
 print('peak',np.argmax(costs),max(costs),'on',max(costs[8:]),'avg',int(np.mean(costs[40:])))
if __name__=='__main__':
 if 'new' in sys.argv:import local124 as new
 for m,k in [(7,10),(0,0),(6,8)]:profile(new,m,k)
