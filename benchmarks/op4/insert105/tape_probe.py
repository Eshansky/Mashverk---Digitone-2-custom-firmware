"""Measure the current Tape with a fixed low-level input and independent controls."""
from acoustic import *
import fx100
s=fresh()
init=[p[-1] for p in fx100.fx[0][1]]
def test(**kwargs):
 p=[0]*6+[64,127]
 for k,n in kwargs.items():p['wow flut age sat bump wear bias mix'.split().index(k)]=n
 return p
params=[test(mix=0),test(),test(wow=127),test(flut=127),test(age=127),test(sat=54),test(sat=127),test(bump=127),*[test(wear=j) for j in [5,64,96,117,118,127]],test(bias=127),init]
def field(i,slot):
 word=s.mem.r(d.fx.STATE+256*i+4*slot)
 return struct.unpack('<f',struct.pack('<I',word))[0]
mx=[]; delays=[]; wear=[]
for j in range(4200):
 x=np.tile(.1*np.sin(2*np.pi*(j*32+np.arange(32))/48),(16,1))
 x[7:14]=.1
 v=[0x4100|((j%8)<<9)|p[(j+7)%8] for p in params]
 z=render(s,v,x)
 assert np.isfinite(z).all()
 if j>99:
  mx.append(z)
  delays.append([field(i,23) for i in (2,3)])
  wear.append([field(i,33) for i in range(8,14)])
mx=np.array(mx)
for i in [0,1,4,5,6,7,15]:
 db=20*np.log10(np.sqrt(np.mean(mx[:,i,:]**2))/(.1 if i==7 else .1/np.sqrt(2)))
 print(params[i], 'rms change dB', round(float(db),3))
for c in np.array(delays).T:
 peaks=np.nonzero((c[1:-1]>c[:-2])&(c[1:-1]>c[2:]))[0]
 print('Delay span samples', c.min(),c.max(), 'peak spacing in blocks',np.diff(peaks)[:5])
for p,c in zip(params[8:14],np.array(wear).T):
 print('wear',p[5], 'max loss in dB',round(-20*np.log10(c.min()),4), 'mean gain dB',round(20*np.log10(c.mean()),4))
