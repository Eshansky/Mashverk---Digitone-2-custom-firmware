"""Exercise retired IDs, history reset, bypass, sweeping parameters and missing packets."""
from a100 import *
s=fresh()
rng=np.random.default_rng(445)
high=0.
count=0
bypassed=0
for j in range(4096):
 if j%8==0:
  p=rng.integers(0,128,(16,8)).tolist()
  p[0]=[127]*8
  p[1]=[0]*6+[64,127]
  p[2]=[127]*7+[0]
  p[3]=[0,0,0,127,0,0,0,127]
  p[4]=[0,0,0,127,0,0,127,127]
 x=rng.uniform(-.95,.95,(16,32)).astype('<f4')
 v=[word(2,q,j,gen=(j//256)&1) for q in p]
 if j%61==0:v[7]=0
 if j%19==1:v[8]=0x6500
 if j%17==1:v[9]=0x5100
 if (j//256)%2:x[10:]=0
 if j%17==4:x[11,0]=np.nan
 if j%17==5:x[12,31]=np.inf
 out=render(s,v,x)
 # An inactive MIX=0 is an exact wire, including nonfinite test patterns.
 # Require those bits to match, and every other sample to be finite.
 bad=np.argwhere(~np.isfinite(out))
 for t,k in bad:
  t,k=int(t),int(k)
  assert not np.isfinite(x[t,k]) and state(s,t,2) and not state(s,t,18),(j,t,k)
  assert out[t,k].view('u4')==x[t,k].view('u4')
  bypassed+=1
  out[t,k]=0
 assert np.array_equal(out[2],x[2])
 assert abs(out[1]-x[1]).max()<1e-6
 if j%256<7:assert np.array_equal(out[:10],x[:10])
 if j%256>11 and (j//256)%2:
  assert not np.any(out[10:])
  count+=1
 if j%61==0:assert np.array_equal(out[7],x[7])
 if j%19==1:assert np.array_equal(out[8],x[8])
 if j%17==1:assert np.array_equal(out[9],x[9])
 high=max(high,float(abs(out).max()))
print('Non-finite injected samples that passed through MIX=0 bit for bit',bypassed)
print('4096 blocks, 16 lanes, moving settings, gen changes, isolated writes, stale or missing words, bypass, NaN and inf inputs. Absolute output peak',high,'silence blocks after reassignment',count,'PASS')
