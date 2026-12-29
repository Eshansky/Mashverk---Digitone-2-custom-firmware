from bench127 import *
import layout131 as ly,peq70
def block(x,b,params,n=1,bpm=120,fl=0,fx=0):
 f=e.frame(b,n=n,note=57)
 for j in range(n):
  f.header(FR.MACHINE,j,18)
  for s,v in zip(ly.slots,params):f.param(j,s,int(v*256))
  if fl:
   f.header(FR.FILTER,j,fl)
   for i,v in enumerate(([32,127,0] if fl==6 else [64,46,70] if fl==8 else [37,56,80] if fl==9 else [44,72,86])+[64,0,0,127,100,72,1,0,127,0,0]):f.param(j,66+i,v<<8)
   if fl==7:
    for sl,d in zip(peq70.slots,peq70.defaults):f.param(j,sl,d<<8)
  if fx:f.put(298+146*j,fx)
 f.put(216,int(bpm*120))
 res=meter(x,setup(f,b).to_bytes())
 assert not x.s.pcstk and not x.s.loopstk
 a=np.stack([e.as_float(a) for a in e.allout(x)[1]])
 assert np.isfinite(a).all()
 return a,cycles(res)*.00015,x.s.mem.r(G.SKIPMASK)
def note(update={},n=1,count=105,bpm=120,fl=0):
 x=new();put(x,0,np.concatenate([tone(),-tone()]));put(x,127,tone())
 v=ly.initial[:]
 for k,val in update.items():v[k]=val
 z=[];cost=[];sk=0
 for b in range(count):
  a,r,s=block(x,b,v,n,bpm,fl);z.extend(a[0]);cost.append(r);sk|=s
 q=np.array(z[32*16:]);hz=np.argmax(abs(np.fft.rfft(q*np.hanning(len(q)),48000)))
 print(update,n,fl,'Hz',hz,'peak',np.max(abs(q)),'voices',np.count_nonzero(np.any(a,axis=1)),'avg, peak',round(np.mean(cost[32:]),3),round(max(cost),3),'skip',hex(sk),flush=True)
 return q,hz,sk
if __name__=='__main__':
 a,h,s=note();assert h==220 and s==0
 for j,u in [({1:0,9:104,11:127,8:76},440),({1:0,17:104},110),({1:0,17:104,18:127,19:126},55),({1:0,17:104,16:76,19:65},220)]:
  b,h,s=note(j);assert abs(h-u)<2 and not s
 for v in (0,24,63.5,127):
  b,h,s=note({2:v});assert np.max(np.abs(b-(1-2*v/127)*a))<1e-6
 b,h,s=note({3:38,9:104,11:127});assert np.max(abs(b-a))<1e-6
 assert not np.any(note({3:37,11:37,9:104})[0])
 for n in (1,8,12,16):
  for fl in (0,8,9,10) if n>8 else (0,):
   note({0:70.25,9:78,11:127,17:62,13:87,6:93,7:6,14:98,15:9,20:100,22:20},n,85,133,fl)
