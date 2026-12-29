"""Run a real HW128 writer on a sparse disk, then mount the same disk in HW130."""
from paths129 import *
import contextlib
@contextlib.contextmanager
def old():
 root,candidate,symbols=rig.ROOT,rig.CANDIDATE,ui.copy()
 try:
  rig.ROOT=root.parent/'wt128'
  rig.CANDIDATE=rig.ROOT/'stage/DN2-HW128-OS1.11.syx'
  assert hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest()=='93a13d39a44677c0a41b2c9824212f492d30eae975e3eb2bb46c3a2393621d63'
  ui.update(json.loads((rig.ROOT/'cf/hw41/symbols.json').read_text()))
  yield
 finally:
  rig.ROOT,rig.CANDIDATE=root,candidate
  ui.clear();ui.update(symbols)
def seed_twin(d):
 for k in range(64):
  name=('Sample %02d'%(k+1)).encode()
  src=em.fixture(66+2*k)
  for side in (2*k,2*k+1):
   head=(be(0x54575331,side,10+side,len(src),zlib.crc32(src))+name).ljust(508,b'\0')
   at=side*524288
   d.twin.data[at:at+512]=head+be(zlib.crc32(head))
   d.twin.data[at+512:at+512+len(src)]=src
def run():
 d=Both();seed_twin(d)
 n,b=wav(1)
 with old():
  a,x=boot(d)
  upload(a,x,n,b)
  assert a.status()[4:8]==(1,0,0,0)
  assert a.ask(0x22,b'/WT001-10000-All Waves\0')==b'\1'+be(0x5aba3d7b,16448)
  assert a.rd(a.symbols['ready_count'])==64
 print('HW128 wrote WT001, simulated full TWIN, reference CRC 5ABA3D7B')
 g,y=boot(d)
 assert g.status()[4:9]==(1,0,0,0,3)
 assert items(g,'/CYCLE')=={b'All Waves':('F',0x5aba3d7b,16448)}
 assert len(items(g,'/TWIN'))==64
 check(y,0,10000,b)
 assert g.rd(g.symbols['ready_count'])==64
 assert not g.ask(64,be(16448)+b'/TWIN/Overflow\0')[0]
 assert d.counts()==(2,0)
 send(g,y,'/CYCLE/New',b)
 check(y,1,10000,b)
 assert len(items(g,'/CYCLE'))==2 and d.counts()==(4,0)
 print('PASS migration without reactivation, TWIN full, automatic slot 2, TWIN unchanged')
 assert g.ask(32,b'/TWIN/Sample 24\0')==b'\1'
 drain(g,y)
 send(g,y,'/TWIN/New',b,False)
 assert g.mem(g.bss+23*76+12,4)==b'New\0'
 for k in range(64):
  if k!=23:assert g.mem(g.bss+76*k+12,10)==('Sample %02d\0'%(k+1)).encode()
 h,z=boot(d)
 assert h.rd(h.symbols['ready_count'])==64 and h.status()[4]==2
 assert items(h,'/CYCLE')==items(g,'/CYCLE') and items(h,'/TWIN')==items(g,'/TWIN')
 check(z,0,10000,b);check(z,1,10000,b)
 print('PASS TWIN slot 24 recycled, 63 other IDs unchanged, same name across banks, cold boot')
 for i in range(3,129):
  sample=em.fixture(4160)
  send(h,z,'/CYCLE/Auto %03d'%i,sample)
  check(z,i-1,10000,sample)
 assert h.status()[4]==128 and len(items(h,'/CYCLE'))==128
 saved=d.counts()
 assert not h.ask(64,be(4160)+b'/CYCLE/Over\0')[0]
 assert d.counts()==saved
 print('PASS all 128 occupied, no overwrite on overflow, no writes to TWIN')
 with old():
  q,r=boot(d)
  assert q.status()[4:9]==(128,0,0,0,3) and q.rd(q.symbols['ready_count'])==64
  check(r,0,10000,b);check(r,1,10000,b);check(r,127,10000,sample)
 print('PASS HW128 can read the same media after HW130, without migration')
if __name__=='__main__':run()
