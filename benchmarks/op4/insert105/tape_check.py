"""BIAS sweep, silent input, reset, wear continuity and fixed frequency tests."""
from a100 import *
def tx(p,j):
 return 0x4100|((j%8)<<9)|p[(j+7)%8]
def db(x):return 20*np.log10(max(np.sqrt(np.mean(x.astype(float)**2)),1.e-18))
s=fresh()
x=np.zeros((16,32),dtype='f')
for j in range(256):
 v=[tx([127]*6+[(j//8*51+i*9)%128,127],j) for i in range(16)]
 assert not np.any(render(s,v,x))
print('Zero input, all settings at maximum with changing bias remains silent PASS')
s=fresh()
field=[]
o=[]
for j in range(1800):
 phase=(np.arange(32)+j*32)/48000
 v=[tx([0,0,0,54,0,0,[0,64,127][i%3],127],j) for i in range(12)]
 v+=[tx([0,0,0,0,0,0,64,127],j),tx([0,0,0,54,0,0,127*((j//40)%2),127],j),tx([127]*7+[0],j),tx([0,0,0,110,0,0,0,127],j)]
 x=np.stack([.1*np.sin(phase*2*np.pi*f) for f in [100]*3+[1000]*3+[6000]*3+[12000]*3+[125,125,10000,500]]).astype('f')
 x[15]*=2
 if j>=1200:x[:]=0
 z=render(s,v,x);o.append(z)
 assert np.isfinite(z).all() and np.max(abs(z))<1
 assert np.array_equal(z[14],x[14])
 assert np.max(abs(z[12]-x[12]))<1.e-7
 if j>=1200 and j>=1690:assert np.max(abs(z))<1.e-7
 field.append(fstate(s,13,38))
y=np.concatenate(o,axis=1)
for i,fq in enumerate([100,1000,6000,12000]):
 delta=[float(db(t)-20*np.log10(.1/np.sqrt(2))) for t in y[3*i:3*i+3,4800:33600]]
 print(fq,'Hz, BIAS 0 / 64 / 127, dB',*[round(t,3) for t in delta])
 if i==2:assert delta[0]>delta[1]+1 and delta[1]>delta[2]+2
 if i==0:assert max(delta)-min(delta)<1
r=y[13,3200:36800]
jump=np.abs(np.diff(r)).max()
print('125 Hz sine, flipping 0/127 every 26.67 ms, largest jump',round(float(jump),7),'BIAS state slew',max(abs(np.diff(field[50:]))))
assert jump<.0035 and max(abs(np.diff(field[50:])))<.12
print('Silent tail, MIX=0, neutral settings, moving BIAS PASS')
# Run exactly the same wear trajectory for all depths, including both sides of 117.
s=fresh(); cfgs=[0,5,20,32,48,64,80,96,112,116,117,118,119,120,126,127]
gains=[]
for j in range(2600):
 # Mirror RNG seed to make playing conditions equal across physical lanes.
 if j==4:
  for i in range(16):s.mem.w(STATE+256*i+4*29,0x1dc25101)
 v=[tx([0,0,0,0,0,w,64,127],j) for w in cfgs]
 z=render(s,v,.1*np.ones((16,32),'f'))
 if j>120:gains.append([fstate(s,i,33) for i in range(16)])
a=np.array(gains)
assert np.all(np.diff(a,axis=1)<=1.e-6)
res=-20*np.log10(a.min(axis=0))
print('WEAR max drop dB, same PRNG seed:',dict(zip(cfgs,[round(float(i),3)for i in res])))
assert 0 < res[11]-res[10] < .5
print('WEAR monotonic with identical wear events PASS')
