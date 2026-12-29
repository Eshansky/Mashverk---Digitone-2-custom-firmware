"""Replay two engines in the Python interpreter independent of the CSim fast path."""
from compare116 import *
import candidate116 as fw
import sim
print('HW116',hashlib.sha256(fw.syx.read_bytes()).hexdigest(),flush=True)
assert fw.dsp==code
a=e.sf.Frame(im,base.p/'final.snap.gz',cls=sim.Sim)
b=e.sf.Frame(newimg,home/'final.snap.gz',cls=sim.Sim)
x,y=capture(a),capture(b)
seen=set()
for i in range(18):
 f=e.frame(i,n=2,note=48)
 for j in range(2):
  f.header(FR.MACHINE,j,16+j)
  p=init[j][:]
  if 2<=i<=8:p[8 if j else 12:]=[0]*(8 if j else 4)
  if i>11 and j==0:p[4:8]=[20,58,108,11]
  for s,q in zip(e.dr.slots,p):f.param(j,s,q<<8)
  f.put(298+146*j,0x5000|((i%8)<<9)|default[(i+7)%8])
 raw=setup(f,i).to_bytes()
 for u in (a,b):u.block(raw)
 main,tr=verify(a,b,x,y)
 seen.update(np.where(np.any(tr,axis=1))[0].tolist())
 assert all(a.s.mem.r(0x200de000+4*j)==b.s.mem.r(0x200de000+4*j) for j in range(128))
 print('block',i,'peak',float(np.max(abs(tr))),flush=True)
assert seen=={0,1} and b.s.mem.r(0x200de000)&0xf000==0x5000
print('Python SHARC interpreter 18 paired frames, mixed synths, Disperser state and output PASS')
