import bridge as e
import candidate114 as cand
from pathlib import Path
from mix_defaults import setup
import numpy as np
from dnfw.perc import guard as G
root=cand.p
image=e.sf.image_from_sec7(cand.dsp)
def new114(cls=e.simc.CSim):
 x=e.sf.Frame(image,root/'c-114-main.snap.gz',cls=cls)
 cand.check(x.s.mem)
 return x
def capture(x):
 stages=[]
 def observe(s,ins):
  if s.pc==0x1c3082:stages.append(e.as_float(cand.words(s.mem,0x268438,64)))
 x.s.on_insn=observe
 x.s.on_insn_pcs={0x1c3082}
 return stages
def verify(a,b,x,y):
 assert len(x)==len(y)==1 and x[-1].tobytes()==y[-1].tobytes()
 main=x.pop();y.pop()
 assert np.isfinite(main).all()
 assert not any(z.s.mem.r(G.SKIPMASK) or z.s.pcstk or z.s.loopstk for z in (a,b))
 cand.check(b.s.mem,post=True)
 aa=e.allout(a);bb=e.allout(b)
 assert aa[1:]==bb[1:] and aa[0][:8]==bb[0][:8]
 tracks=np.stack([e.as_float(row) for row in aa[1]])
 assert np.isfinite(tracks).all()
 return main,tracks
