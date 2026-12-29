from bench115 import *
from hashlib import sha256
import random
p=Path(__file__).parent
rng=random.Random(4829381)
proto=e.sf.Frame(e.sf.image_from_sec7((p/'proto7.bin').read_bytes()),p/'proto.snap.gz',cls=cm.CSim)
x=new()
h1,h2=capture(proto),capture(x)
typ=[16,17]*8
pk=0; masks=set()
for b in range(384):
 v=[rng.randrange(128)for _ in range(16)]
 v[0]=rng.uniform(45,75)
 if b%8==0:fx=[rng.randrange(128) for _ in range(8)]
 if b%16==0:
  fx=[0,0,127,127,127,0,127,127] if b%32==0 else [127]*8
 raw=packet(typ,b,16,v,36+(b//64)*10,fx)
 for z in proto,x:
  r=meter(z,raw);masks.add(z.s.mem.r(G.SKIPMASK))
  if z is x:pk=max(pk,cycles(r))
 main,tr=verify(proto,x,h1,h2)
assert masks=={0}
print('384 pairs moving settings, alternating VECTOR/SPECTRAL, 16 Disperser, bit-exact, finite, no skips. HW115 stress peak',round(pk*.00015,2),flush=True)
# Compare actual render of three instances at the same time via different channels.
def listen(t,vs,q,note=57,N=112):
 a=new()
 pcm=[]
 for b in range(N):
  f,c,sk=render(a,t,b,1,params=vs,note=note,fx=q)
  assert not sk
  pcm.extend(f[0])
 return np.array(pcm)
for t in (16,17):
 v=init[t-16]
 a=listen(t,v,None);b=listen(t,v,[127]*7+[0]);d=listen(t,v,default)
 print(t,'dry identical',np.array_equal(a,b),'wet RMS',np.std(d),'dry RMS',np.std(a),'wet diff',np.std(a-d),flush=True)
 assert np.array_equal(a,b) and np.std(a-d)>.0001
 for sem in (-12,0,12):
  v0=v[:];v0[0]=64+sem
  s=listen(t,v0,None)
  freq=np.argmax(abs(np.fft.rfft(s*np.hanning(len(s)),48000)))
  print(t,sem,freq,flush=True)
  assert abs(freq-220*2**(sem/12))<=1
for k in range(8):
 v=[64,0,64,0,64,64,0,127]+[127*int(i==k) for i in range(8)]
 a=listen(17,v,None)
 fq=np.argmax(abs(np.fft.rfft(a*np.hanning(len(a)),48000)))
 print('H',k+1,fq,flush=True)
 assert abs(fq-220*(k+1))<=1
for k in range(4):
 v=[64,(k&1)*127,(k>>1)*127,0,0,42,84,127]+[64]*4+[127]*4
 a=listen(16,v,None)
 v[12+k]=0
 b=listen(16,v,None)
 print('Corner',k,np.std(a),np.std(b),flush=True)
 assert np.std(a)>.001 and np.std(b)==0
print('PASS',flush=True)
