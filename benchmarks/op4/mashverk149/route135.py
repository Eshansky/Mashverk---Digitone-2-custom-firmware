from bench135 import *
def run(source=0,width=127,fl=0,fx=0,lev=100,types=[18,19],tag='',tr=None,dur=38):
 x=setup135();seq=[];cost=[];sk=0
 for b in range(dur):
  c,v,m=play(x,b,types,source,width,fl,fx,srclev=lev,tr=tr)
  a=floats(x,0x257ee8,64*len(types)).reshape(-1,2,32)
  assert np.isfinite(a).all()
  seq.append(a);cost.append(c);sk|=m
 assert not sk
 out=np.concatenate(seq[10:],axis=2)
 print(tag,'level',lev,'W',width,'filter',fl,'fx',hex(fx),'rms',np.sqrt(np.mean(out*out,axis=2)).round(7).tolist(),'masks',x.r(MAP+4),x.r(MAP+12),flush=True)
 return out
if __name__=='__main__':
 a=run(width=0)
 b=run()
 z=run(lev=0)
 c=run(types=[19,18],source=1)
 d=run(source=15,tr=[15,3]+[k for k in range(16) if k not in [3,15]])
 n=run(source=1)
 q=run(source=1,types=[18,19,19])
 f=run(fl=8)
 g=run(fx=0x6000)
 h=run(fx=0x5000)
 for t in [z,c[::-1],d,f,g,h]:
  print('bus max delta',np.max(abs(b[1]-t[1])))
 assert np.array_equal(a[1,0],a[1,1]) and np.max(abs(b[1,0]-b[1,1]))>.00001
 assert np.max(abs(a[1,0]-b[1].mean(axis=0)))<1.e-7
 assert np.max(abs(b[1]-d[1]))<1.e-7
 assert np.max(abs(b[1]-c[0]))<1.e-7
 assert not np.any(n[1]) and not np.any(q[1:])
 assert not np.any(z[0]) and np.array_equal(z[1],b[1])
 assert all(np.max(abs(t[1]-b[1]))>1e-5 for t in (f,g,h))
 print('PASS')
