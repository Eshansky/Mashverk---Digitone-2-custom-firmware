from dsp135 import *
from kernel import p
import dspfilters as filters
import hashlib
def build140():
 loc.p=p
 fw=(p.parent/'wt139r/final7.bin').read_bytes()
 assert hashlib.sha256(fw).hexdigest()=='0c4209f97773bf5626d15eef3efe058e515a3b94dede00a50d3cdabf53fdb66a'
 fw=filters.rebuild(fw)
 dst=bytearray()
 v=pad(voice())
 assert CODE+len(v)<=DIRWT
 for h in bs.walk(fw).blocks:
  if h.target==CODE:
   print('CYCLE',h.count,'->',len(v))
   dst+=bs.block(CODE,v)
  else:dst+=fw[h.offset:h.end]
 for t,q in peak135.items():
  for a,old,w in [(D.dm_to_load(ft.COST),(prior140[t]*5+3)//4,fixed135[t]),(D.WORST_DDR+4*costs.MNM_BASE,prior140[t],q)]:
   at=a+t*4
   assert bs.read_span(dst,at,4)==struct.pack('<I',old),(t,old,bs.read_span(dst,at,4).hex())
   bs.write_span(dst,at,struct.pack('<I',w))
 from spread140d import insert140
 out=D._finish(insert140(dst))
 assert len(out)<1048576
 (p/'final7.bin').write_bytes(out)
 print('DSP',len(out),'room',1048575-len(out))
if __name__=='__main__':build140()
