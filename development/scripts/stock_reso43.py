from pathlib import Path
exec(Path('scripts/hw41_stress.py').read_text().split('rev=int')[0])
import numpy as np
from dnfw.waverider import voice as V
img=m.Image(dk,stock)
with tempfile.TemporaryDirectory(dir=m.OUT) as tmp:
 snap,source=m.snapshot_path(dk,stock,Path(tmp))
 init=m.init_on(snap,source,img)
cases=[(ft,q) for ft in [0,1,4] for q in [0,64,96,112,127]]+[(6,0)]
cut=int(sys.argv[1]);warm=int(sys.argv[2]);blocks=int(sys.argv[3])
def frames(b):
 global block
 block=b
 f=m.base_frame(sound,machines,t0=1,others={t:1 for t in range(1,16)},trigger=b==1,trigger_others=True)
 for t,(ft,q) in enumerate(cases):
  f.header(FR.FILTER,t,ft)
  for k,v in [(66,0),(67,cut),(68,q),(69,64),(79,0)]:f.param(t,k,v<<8)
 return f.to_bytes()
y=np.zeros((16,blocks*32));hits=[0]*16
fed=set();ptrs=[]
def feed(r):
 global ptrs
 if block in fed:return
 fed.add(block)
 ptrs=[m2.word(r.state,V.TRACK_BUFFERS+4*t) for t in range(16)]
 if block< warm:pass
 for p in ptrs:
  for j in range(32):m2.poke(r.state,p+4*j,0x3e800000 if not j and block==warm else 0)
def tap(r):
 p=m2.word_reg(r,'R12')
 if p in ptrs and block>=warm:
  t=ptrs.index(p);i=(block-warm)*32
  y[t,i:i+32]=m2.floats(r.state,p,32);hits[t]+=1
  if t==15:print(block, np.round(np.max(abs(y[:,i:i+32]),axis=1),5),flush=True)
r=m.run_blocks(init,frames,warm+blocks,extra_hooks={0x1c98b3:feed,m.m3.AMP_STAGE:tap})
print(r['ok'],r.get('halt'),hits,flush=True)
np.save('../builds/HW43/checks/stock%d.npy'%cut,y)
for row,case in zip(y,cases):
 z=20*np.log10(abs(np.fft.rfft(row*4,48000))+1e-10)
 print(case, np.round([z[0],z.max(),z.argmax(),z[10000],max(abs(row[-32:]))],4))
