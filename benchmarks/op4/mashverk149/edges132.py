"""Isolate late kit changes, duplicates, sparse volumes and corruption. Local emulator only."""
from paths129 import *
import drum_layout as dr, layout131 as cy
import bank_time as bt
from contextlib import redirect_stdout
import io
def sample(d,k,src,corrupt=False):
 for side in (k*2,k*2+1):
  h=(be(0x54575331,side,10+side,len(src),zlib.crc32(src))+('Test %02d'%k).encode()).ljust(508,b'\0')
  at=side*524288
  d.twin.data[at:at+512]=h+be(zlib.crc32(h))
  d.twin.data[at+512:at+512+len(src)]=src
  if corrupt and side%2:d.twin.data[at+512+65]^=2
def wt(d,k,src,b,corrupt=False):
 name='WT%03d-10000-Test %d'%(k+1,k)
 h=(be(0x57483138,k+128*b,b+1,len(src),zlib.crc32(src),zlib.crc32(d.get(ROOT,1)))+name.encode()).ljust(508,b'\0')
 d.seed(slot(b,k),h+be(zlib.crc32(h)))
 buf=bytearray(src+bytes(-len(src)%512))
 if corrupt:buf[700]^=64
 d.seed(start(b,k),bytes(buf))
def setup(g,rows,base=0x4210c08c):
 b=bytearray(52+1163*16)
 for t,(typ,x,y) in rows.items():
  at=52+t*1163;b[at+222]=typ
  maps=(dr.slots[1],dr.slots[5]) if typ==15 else (cy.slots[3],cy.slots[11])
  for k,v in zip(maps,[x,y]):b[at+20+2*k]=v
 g.u.mem_write(base,bytes(b));g.wr(0x800052a0,base)
def check_twin(x,k,src):
 data=np.frombuffer(src[64:],'>i2').astype('f')/32768
 assert x.s.mem.r(e.DIR+4*k)==len(data)
 a=np.fromiter((x.s.mem.r(e.RAM+1048576*k+4*j) for j in range(len(data))),dtype='<u4').view('<f4')
 assert np.array_equal(a,data)
def run(d):
 g=Unit(d);x=new()
 for bad in (0,1,0x46800000,0x800052a0,0xffffffff):
  g.wr(0x800052a0,bad)
  assert bt.selected(g.ask)==(set(),set())
 print('PASS uninitialized pointers and bounds')
 for t in range(16):
  setup(g,{t:(15,0,64),(t+1)%16:(18,0,127),(t+2)%16:(15,63,127),(t+3)%16:(17,12,24)})
  assert bt.selected(g.ask)==({0,63,64,191},set())
 print('PASS both selectors on all 16 tracks, duplicate reverse, first and last slots')
 g.wr(0x800052a0,0)
 events=[]
 for j in range(30000):
  if j==20:
   setup(g,{15:(15,0,126),0:(18,126,127),4:(15,127,1),3:(18,125,127),8:(7,56,47)})
   assert bt.selected(g.ask)==({62,63,189,190,191},set())
  if j%10==0:
   g.tick()
   if j==150:assert not g.ask(64,be(4160)+b'/CYCLE/Busy\0')[0]
   if g.rd(g.symbols['cy']+196608+512)==6:break
  if g.mem(g.symbols['dirty109'],8)!=bytes(8) or g.rd(g.symbols['wt_job'])==1:
   sync(g,x.s,j&1)
   if not g.rd(g.symbols['active109']):
    for k in range(192):
     if k in events:continue
     if x.s.mem.r(e.DIR+4*k if k<64 else 0x200e8c00+8*(k-64)):events.append(k)
 else:raise AssertionError('stalled')
 print('published',events,'status',g.status()[:9])
 assert events[:4]==[0,63,190,191] and len(events)==len(smp)+3
 assert bt.selected(g.ask)==({62,63,189,190,191},{63,190,191})
 assert g.status()[4:8]==(3,0,1,1)
 for k in (3,126,127):check(x,k,10000,pcm)
 for k,src in smp.items():check_twin(x,k,src)
 print('PASS late kit, holes, corrupt preferred copies, missing fallback, blocked host write, PCM')
 def display():
  out=io.StringIO()
  with redirect_stdout(out):bt.monitor(g.ask,bt.time.monotonic())
  s=out.getvalue();print(s.strip());return s
 assert 'недоступные слоты кита — TWIN 63, CYCLE 126' in display()
 setup(g,{14:(15,0,127),2:(18,126,127)})
 assert 'Слоты текущего кита готовы (3)' in display()
 assert d.counts()==(0,0)
 print('PASS status utility, zero bank writes')
d=Both()
smp={i:em.fixture(64+n*2) for i,n in enumerate([723,1,2,3,247,248,249,359,360,361,719,720,721,240000])}
smp[63]=em.fixture(64+997*2)
for k,v in smp.items():sample(d,k,v,k==63)
pcm=wav(2)[1]
for k in [3,126,127]:wt(d,k,pcm,0)
wt(d,125,pcm,1,True);wt(d,127,pcm,1,True)
run(d)
