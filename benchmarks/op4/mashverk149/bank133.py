from bench127 import cm
"""Compare HW132 and HW143 with an identical complete sample bank, four base slots and four locks."""
from schedule132 import d,raw,kit,ready
from locks133 import *
for v in [140,132]:
 rig.ROOT=p if v==140 else p.parent/'wt132'
 ui.update(json.loads((rig.ROOT/'cf/hw41/symbols.json').read_text()))
 rig.CANDIDATE=rig.ROOT/f'stage/DN2-HW{v}-OS1.11.syx'
 assert (rig.ROOT/'final7.bin').exists()
 print('version',v,hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest())
 g=Unit(d);x=e.sf.Frame(e.sf.image_from_sec7((rig.ROOT/'final7.bin').read_bytes()),rig.ROOT/'final.snap.gz',cls=cm.CSim)
 setup(g,{0:(15,127,1),15:(18,51,74)})
 blank(g)
 for row in [(0,0,35,66),(0,15,41,2,0x7801),(15,7,35,72),(15,127,52,73,0x7801)]:
  putlock(g,*row)
 basic={62,63,115,138};locked={2,61,136,137}
 order=[];times={}
 for j in range(60000):
  if j%30==0:
   g.tick()
   for tag,w in [('kit',basic),('kit and locks',basic|locked)]:
    if tag not in times and w<=set(order):
     times[tag]=j/1500
     print(v,tag,'seconds',times[tag], 'count',len(order))
     if v==140:
      assert pattern(g.ask)==(basic|locked,w,basic)
   if g.rd(g.symbols['cy']+196608+512)==6:break
  if g.mem(g.symbols['dirty109'],8)!=bytes(8) or g.rd(g.symbols['wt_job'])==1:
   sync(g,x.s,j&1)
   if g.rd(g.symbols['active109'])==0:
    for k in range(140):
     if k not in order and ready(x,k):order.append(k)
    if len(order)==8: print('first 8',order)
 else:raise AssertionError('stalled')
 assert len(order)==140 and g.status()[4:9]==(75,0,0,0,3) and g.rd(g.symbols['ready_count'])==64
 if v==140:
  assert set(order[:4])==basic and set(order[4:8])==locked
 for k,(tag,src) in enumerate(raw):check(x,k,int(tag[6:11]),src)
 for k in range(64):check_twin(x,k,em.fixture(113488+(48 if k==63 else 0)))
 assert d.counts()==(0,0)
 print(v,'all 140 ready',j/1500,'seconds, PCM and no writes PASS')
