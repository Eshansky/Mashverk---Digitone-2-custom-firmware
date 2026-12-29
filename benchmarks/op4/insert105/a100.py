from acoustic import *
from dsp100 import STATE,RAM
from fx100 import fx
def params(m):
 a=[p[-1] for p in fx[m-2][1]]
 if m==3:a[0]=10;a[4]=0
 return a
def word(m,p,b,gen=1):
 return (0x4000 if m==2 else 0x7000)|((b&7)<<9)|gen<<8|p[(b+7)%8]
def state(s,t,j):return s.mem.r(STATE+256*t+j*4)
def fstate(s,t,j):return struct.unpack('<f',struct.pack('<I',state(s,t,j)))[0]
def showstate(s,t):
 print(t,[state(s,t,j) for j in range(19)],'state',[round(fstate(s,t,j),5) if j in (19,20,21,27,31) else state(s,t,j) for j in range(19,35)])
def run():
 for m in range(2,4):
  s=fresh()
  a=params(m)
  print('effect',m,a,flush=True)
  wet=[]
  for b in range(48):
   x=.18*np.sin(2*np.pi*(np.arange(32)+b*32)*400/48000)[None,:]*np.ones((16,1))
   y=render(s,[word(m,a,b)]+[0]*15,x)
   assert np.array_equal(y[1:],x[1:].astype('f')) and np.isfinite(y).all()
   wet.append(y[0]-x[0].astype('f'))
   if b in [0,7,18,47]:
    showstate(s,0);print('b',b,y[0,:4],x[0,:4],flush=True)
  assert np.max(np.abs(wet))>.00001
  print('peak delta',np.max(np.abs(wet)))
 print('PASS')
if __name__=='__main__':run()
