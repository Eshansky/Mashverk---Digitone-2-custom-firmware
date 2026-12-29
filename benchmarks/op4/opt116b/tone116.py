from compare116 import *
import candidate116 as fw
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest())
old=new
new=chosen
import random
rng=random.Random(4829381)
proto=old()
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
print('384 pairs moving settings, alternating VECTOR/SPECTRAL, 16 Disperser, bit-exact, finite, no skips. HW116 stress peak',round(pk*.00015,2),flush=True)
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


from dnfw.perc import program as P
from dnfw.waverider import dsp as D
import struct
wp=D.L2_SW+(0x200a8000-D.L2_LOAD)//2
ep=0xbed4be
def impulse(parameters,n=320):
 x=new();y=[];hits=0
 def tap(s,ins):
  nonlocal hits
  a=s.mem.r(P.BUFFERS)
  if s.pc==wp:
   for i in range(32):s.mem.w(a+i*4,0x3f800000 if hits==3 and not i else 0)
   hits+=1
  elif hits>=4:y.extend(e.as_float([s.mem.r(a+i*4)for i in range(32)]))
 x.s.on_insn=tap;x.s.on_insn_pcs={wp,ep}
 for b in range(n):
  x.block(packet(16,b,1,fx=parameters))
  assert not x.s.mem.r(G.SKIPMASK)
 assert hits>=n-10 and (hits-3)*32==len(y),(hits,len(y))
 y=np.array(y,np.float64)
 out=abs(np.fft.rfft(y))
 print('stg',parameters[2],parameters[6],'energy',round(np.dot(y,y),7),'peak error dB',round(max(abs(20*np.log10(out))),5),'first',y[:3],flush=True)
 assert np.isfinite(y).all() and abs(np.dot(y,y)-1)<.001 and max(abs(20*np.log10(out)))<.12
 return y
dry=impulse([45,55,0,127,76,78,0,127],32)
assert dry[0]==1.0 and not dry[1:].any()
a=impulse([45,55,127,127,76,78,127,127])
b=impulse([41,95,127,127,89,77,127,127])
assert np.linalg.norm(a-b)>.1
print('Normalized phase cascade impulse response PASS')
