"""Exercise abrupt changes of pitch, timbre, and allpass coefficients, without output limiting."""
from bench115 import *
from candidate115 import syx
print('Candidate',hashlib.sha256(syx.read_bytes()).hexdigest())
rng=np.random.default_rng(115)
for t in [16,17]:
 sh=new()
 peak=0;maxc=0;seen=set()
 for i in range(640):
  n=i//32; j=i%32
  if not (j%8):
   vs=rng.integers(0,128,size=16).tolist()
   vs[0]=[0,127,64,64][j//8]
   if t==16: vs[8:12]=[0,127,64,0]; vs[12:]=[127]*4
   else: vs[7:]=[127]*9
   params=[(n+j//8)%2*127,0 if n%3 else 127,127,127,127-(n+j//8)%2*127,0,127,127]
  f,r,sk=render(sh,t,i,16,params=vs,note=[0,24,57,96,127][n%5],fx=params)
  peak=max(peak,np.max(abs(f)));maxc=max(r,maxc)
  seen.update(np.where(np.any(f,axis=1))[0].tolist())
  assert not sk and np.isfinite(f).all() and peak<8,(i,sk,peak)
 assert len(seen)==16
 print('machine',t,'16 voices, 640 blocks with abrupt pitch and effect sweeps, floating point peak',peak,'max estimated percent',maxc*.00015,'PASS',flush=True)
