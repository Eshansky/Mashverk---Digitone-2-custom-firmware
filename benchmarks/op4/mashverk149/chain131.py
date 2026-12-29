from notes131 import *
import peq70
def chain(wave,k,p):
 x=new();put(x,0,wave);trk=[]
 for b in range(172):
  f=e.frame(b,n=1,note=57)
  f.header(FR.MACHINE,0,18)
  for s,v in zip(ly.slots,ly.initial):f.param(0,s,int(v*256))
  f.header(FR.FILTER,0,k)
  for i,v in enumerate(p+[64,0,0,127,100,72,1,0,127,0,0]):f.param(0,66+i,v<<8)
  if k==7:
   for s,v in zip(peq70.slots,peq70.defaults):f.param(0,s,int(v*256))
  res=meter(x,setup(f,b).to_bytes())
  assert not x.s.mem.r(G.SKIPMASK)
  out=e.allout(x)
  if b>63:
   trk.extend(e.as_float(out[1][0]))
 v=np.mean(np.square(trk))**.5
 assert np.all(np.isfinite(v)) and np.all(v>0),v
 return v
for wave in [tone(),(np.arange(2048)*32-32768).astype('i2')]:
 ref=chain(wave,7,[0,0,0])
 print('CYCLE 220 Hz, track RMS vs flat PEQ',ref)
 for k,p in [(6,[32,127,0]),(8,[64,46,70]),(9,[37,56,80]),(10,[44,72,86]),(10,[0,127,86])]:
  print(k,p,np.round(20*np.log10(chain(wave,k,p)/ref),2))
