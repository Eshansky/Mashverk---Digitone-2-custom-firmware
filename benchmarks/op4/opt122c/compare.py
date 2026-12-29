from fixture import *
import cand
import op4_layout as layout
from dnfw.waverider import dsp as D
import collections
def packed(v):return {a:layout.packed(i,v) for i,(a,*_) in enumerate(layout.params)}
base=[0,96,0,4,70,95,64,1]+[0,7,64,94,0,0,1,100]*4+[0]*4+[64]*4
def series(what,j,l):
 if what=='stress':return dense(6,j,l)
 if what=='random':return patch82(6,j+23*l)
 if what=='stock':return None
 q=base[:];r=(l+j//5)
 if what=='all':
  q[0]=r%12;q[2]=r%4;q[3]=r%5;q[7]=(r//2)%3
  q[40:44]=[(r+i)%10 for i in range(4)]
  q[44:]=[(r*13+18*i)%128 for i in range(4)]
  for i in range(4):
   q[8+8*i:16+8*i]=[(i+l)%2,(r*9+i*33)%128,80,0 if i==r%6 else 110,0,0,99,29]
 elif what=='mute':
  q[0]=[0,7,3,6][r%4]
  for i in range(4):
   if r&(1<<i):q[11+8*i]=0
 elif what=='fm':q[0]=(l+2)%12
 elif what=='wave':
  q[0]=l;q[40:44]=[1+(l+i)%7 for i in range(4)]
 elif what=='cenv':
  q[0]=(l+j//23)%12;q[7]=(j//6+l)%3
  q[40:44]=[0,0,0,0]if j%17<9 else [4,0,1,5]
 elif what=='sweep':
  q[0]=(j//80+l)%12
  q[40:44]=[(j//8+i+l)%10 for i in range(4)]
  q[1]=127;q[7]=l%3
 elif what!='serial':raise ValueError(what)
 return packed(q)
def packet122(what,n,j):
 f=e.make(2,[6]*n)
 for i in range(n):
  f.header(FR.MACHINE,i,6);f.header(FR.LEVEL,i,72<<8);f.header(FR.NOTE,i,((37+7*i) if what not in ('random','all') else (i*17+j//7)%128)<<8)
  f.header(FR.FILTER,i,0)
  for k,v in (series(what,j,i)or {}).items():f.param(i,k,v)
  if j in [1,32,56,57,192] or (j>100 and (i+j)%29==0):f.trigger(i,masks=(34,38,40))
  elif j==49:f.trigger(i,masks=(36,))
 return setup(f,j).to_bytes()
def checkpair(what,n,length):
 x,y=Run(old),Run(cand)
 left,right=capture(x.x),capture(y.x)
 costs=[];peak=0
 for j in range(length):
  pkt=packet122(what,n,j)
  u=x.go(pkt);m=measure(x);v=y.go(pkt);z=measure(y)
  if len(m)!=n:raise ValueError(('rendered',len(m),n))
  state=D.MNM_RENDER_DM+512
  if j<80 or j%4==0:
   for pos in range(state,state+224*n,4):
    if x.r(pos)!=y.r(pos):
     raise AssertionError((what,j,divmod((pos-state)//4,56),hex(x.r(pos)),hex(y.r(pos))))
  main,tracks=verify(x.x,y.x,left,right)
  peak=max(peak,abs(main).max())
  costs.append((u,v,np.mean(m),np.mean(z),max(m),max(z)))
 assert peak>0 or what=='stock'
 ca=np.array(costs)
 a,b=ca[8:,2:4].mean(axis=0)
 print(what,'voices',n,'pairs',length,'mean voice',round(a),round(b),'saved',round((a-b)*100/a,2),'%','max',ca[:,4:].max(axis=0),'peak',round(float(peak),4),'bit exact',flush=True)
if __name__=='__main__':
 for key in sys.argv[1:]or ['stress','stock','serial','fm','wave','mute','cenv','all','random','sweep']:
  checkpair(key,6,96 if key not in ['sweep','random','all','cenv'] else 256)
