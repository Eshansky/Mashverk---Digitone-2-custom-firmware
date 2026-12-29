from test142 import *
from timed117 import tc
from synth142 import sw,LOGIC,STRING
from pathlib import Path
class Old:
 p=Path(__file__).resolve().parent.parent/'wt142'
 dsp=(p/'final7.bin').read_bytes()
def packet143(t,b,n,params=None):
 j=min(b,63)
 f=e.frame(j,n=n,note=57,trig=False)
 for l in range(n):
  f.header(FR.MACHINE,l,t)
  for k,v in zip(dr.slots[:8],params if params!=None else df[t]):f.param(l,k,int(v*256))
  if b==1:f.trigger(l,masks=(34,38))
 return setup(f,j).to_bytes()
def profile(fw,t):
 x=Run(fw)
 for j in range(19):x.go(packet143(t,j,1))
 start=sw(STRING if t==20 else LOGIC)
 print('buf',hex(x.r(C['buf'])), 'pc',hex(start))
 stamps=[]
 def hit(s,ins):
  stamps.append((s.pc,s.icount,tc.lib.hits114(4),tc.lib.hits114(5)))
 x.s.on_insn=hit;x.s.on_insn_pcs={start,0xbe12bf}
 x.go(packet143(t,20,1))
 print(t,stamps,measure(x),np.subtract(stamps[-1],stamps[0]))
if __name__=='__main__':
 for t in (20,21):profile(Old,t)
