"""Exercise actual ISR + DSP RX using simulated TDM return delays and faults."""
from paths129 import *
import inspect, collections
src=inspect.getsource(sync)
src=src.replace('g.u.mem_write(tx,bytes(2048));','delay.append(g.mem(rx,2048));g.u.mem_write(rx,delay.popleft());g.u.mem_write(tx,bytes(2048));')
exec(src)
def run(version,extra,fault=False):
 global delay
 delay=collections.deque([bytes(2048)]*extra)
 rig.ROOT=p if version==136 else p.parent/'wt132'
 rig.CANDIDATE=rig.ROOT/f'stage/DN2-HW{version}-OS1.11.syx'
 ui.update(json.loads((rig.ROOT/'cf/hw41/symbols.json').read_text()))
 d=Both()
 k=1;tag,buf=wav(2)
 h=(be(0x57483138,k,1,len(buf),zlib.crc32(buf),zlib.crc32(d.get(ROOT,1)))+tag.encode()).ljust(508,b'\0')
 d.seed(slot(0,k),h+be(zlib.crc32(h)));d.seed(start(0,k),buf+bytes(-len(buf)%512))
 g=Unit(d);x=new()
 if version==132:
  from bench127 import cm
  x=e.sf.Frame(e.sf.image_from_sec7((rig.ROOT/'final7.bin').read_bytes()),rig.ROOT/'final.snap.gz',cls=cm.CSim)
 for i in range(180):
  g.tick()
  if g.rd(g.symbols['wt_job'])==1:break
 else:raise AssertionError()
 if fault:g.wr(g.symbols['seq'],65530);x.s.mem.w(e.LAST,65529)
 for j in range(8000):
  sync(g,x.s,j&1,8 if j%4<2 else 0,fault and (j in (0,26,27,241,338) or 210<j<220))
  if g.rd(g.symbols['wt_job'])==2:break
 else:raise AssertionError((extra,j,g.rd(g.symbols['seq']),x.s.mem.r(e.LAST)))
 g.tick()
 check(x,1,10007,buf)
 assert g.status()[4]==1 and d.counts()==(0,0)
 print(version,'added delay',extra,'fault',fault,'blocks',j+1,'PCM match PASS')
 return j+1
for a in [0,2,4]:
 x0=run(132,a);x1=run(136,a)
 assert x0==x1
 run(136,a,True)
 print('speed ratio',round(x0/x1,3))
