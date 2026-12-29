import sys,os; sys.path.insert(0,os.environ["Y"])
"""Run real audio frames on booted images. Never write any pointer, L1 or L2 routing table."""
from sharc114 import *
from dnfw.waverider import frame as FR
import math,hashlib
import candidate114 as pack
def wr(x,a,b):x.s.mem.w(a,b)
N=4096
pcm=np.array([[math.sin(i*.05*(1+j))*.55 for i in range(N)] for j in range(2)],dtype='<f4').view('<u4')
custom=e.custom
common=e.sound
# Same packets as the HW113a resource experiments including the primed inserts.
u=(root.parent/'resources113a/route_fractional.py').read_text()
exec(u[u.index('slots='):u.index('def run(')])
v=u[u.index('  f=FR.init_frame'):u.index('  r=m4.unpack_call')]
exec('def make(n,case,b,state):\n'+v+'  return setup(f,b).to_bytes()')
prm['edge']=[64,63,64,127,64,62,64,127]
def new115(cls=e.simc.CSim):
 p=Path(__file__).parent;name=__import__("os").environ.get("TEST","fx")
 return e.sf.Frame(e.sf.image_from_sec7((p/(name+"7.bin")).read_bytes()),p/(name+".snap.gz"),cls=cls)
if __name__=='__main__':
 total=0
 for case,n in [('setFX',16),('mix',0),('mix',16),('mix',8),('tape',16),('rev',16),('var',16),('shift',16),('reverse',16),('edge',16)]:
  a,b=new114(),new115()
  x,y=capture(a),capture(b)
  for z in (a,b):
   wr(z,e.COUNT,2)
   for j in (0,1):
    wr(z,e.DIR+4*j,64 if case=='edge' else N)
    for i,w in enumerate(pcm[j]):wr(z,e.RAM+j*1048576+i*4,int(w))
  seen=set();peak=0
  master=hashlib.sha256()
  for i in range(96):
   pkt=make(n,case,i,a)
   assert pkt==make(n,case,i,b)
   a.block(pkt);b.block(pkt)
   main,tracks=verify(a,b,x,y)
   master.update(main.tobytes())
   seen.update(np.where(np.any(tracks,axis=1))[0].tolist())
   peak=max(peak,float(np.max(abs(main))))
   total+=1
  print(case,n,'96 pairs bit-exact stereo + tracks',len(seen),'active peak',peak,master.hexdigest(),flush=True)
  assert seen==set(range(n)) and bool(peak)==bool(n)
 print(total,'pairs, 16 tracks and pre-clear stereo, no skips/NaN/Inf PASS')
