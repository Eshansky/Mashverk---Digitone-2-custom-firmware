from scene148 import *
from testcf145 import hit
def mask(j):
 if j==0:
  for t in range(1,5):
   for k,v in [(81,0),(82,127),(84,127),(85,0),(90,110)]:half(snd(t)+20+2*k,v<<8)
  half(pat+122196,16)
  for t in range(1,5):
   half(pat+1701*t,0x7801)
   half(pat+1701*t+16,0x381)
   half(pat+76368+256*t+16,t)
   u.mem_write(pat+27216+6*t,bytes([t,8,60,100,16,0]))
  for _ in range(48):call(rcv['twin_poll'],0)
  assert rd(SH+52)==30
 if j in (55,132):
  for t in range(1,5):hit(t,length=120,full=True)
 if j==100:
  for t in range(1,5):hit(t,flags=0x7801,locks=[(90,0)],full=True)
 return (31,(-18,63,127,127))
a,q,c=run(4,31,frames=184,n=4,ctl=mask)
wet=abs(a[:,3:5]).max(axis=(1,2))
src=abs(a[:,0]).max(axis=1)
dry=abs(a[:,2]).max(axis=1)
for x,z in [(32,53),(67,98),(110,126),(143,180)]:
 print(x,z,'source',src[x:z].max(),'dry',dry[x:z].max(),'wet',wet[x:z].max())
 assert src[x:z].max()>0
 if x in (32,110):assert dry[x:z].max()==wet[x:z].max()==0
 else:assert dry[x:z].max()>0 and 0<wet[x:z].max()<.29*dry[x-1:z].max()
print('4 gated BUS, TAIL and FILT, locks, reopen, no extra voice send PASS')
