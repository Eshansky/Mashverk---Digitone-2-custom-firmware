"""Guest instructions in the packaged ColdFire code only, not processor cycles."""
from locks133 import *
def measure(g,func):
 count=0
 def tick(*_):
  nonlocal count
  count+=1
 hook=g.u.hook_add(uc.UC_HOOK_CODE,tick,begin=0x46860000,end=0x46872dc0)
 try:func()
 finally:g.u.hook_del(hook)
 return count
def probe(version):
 rig.ROOT=p if version==135 else p.parent/'wt132'
 ui.update(json.loads((rig.ROOT/'cf/hw41/symbols.json').read_text()))
 rig.CANDIDATE=rig.ROOT/f'stage/DN2-HW{version}-OS1.11.syx'
 print(rig.CANDIDATE.name,hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest())
 d=Both();sample(d,0,em.fixture(190064))
 g=Unit(d)
 for counter in range(10):
  g.tick()
  if g.rd(g.symbols['offset'])==65536:break
 else:raise AssertionError()
 n=measure(g,g.tick)
 assert g.rd(g.symbols['offset'])==131072
 g.tick()
 assert g.rd(g.symbols['ready_count'])==0 and g.rd(g.symbols['dirty109'])==1
 def emit(h,ack):
  return measure(g,lambda:call(g,g.symbols['twin_tdm'],h,ack))
 emit(0,0)
 count=emit(1,1)
 pkt=g.mem(0x4e6e0900,2048)
 assert pkt[32:36]==be(0xa56b72)
 print('64KiB poll',n,'full TDM packet',count)
 if version==135:
  def scan():return measure(g,lambda:call(g,g.symbols['selection133'],0x46060000,0x46060040))
  blank(g)
  setup(g,{t:(15 if t%2 else 18,0,127) for t in range(16)})
  print('scan 16 tracks, no locks',scan())
  apply(g);print('scan 3 relevant tracks, mixed locks',scan())
  setup(g,{t:(15 if t%2 else 18,0,127) for t in range(16)})
  blank(g)
  for t in range(16):
   for j,k in enumerate((35,41 if t%2 else 52)):
    putlock(g,t,0,k,0)
    ix=g.mem(PAT+97872+20640+101*t+k,1)[0]
    g.u.mem_write(PAT+97872+258*ix+2,b''.join(struct.pack('>H',i<<8) for i in range(128)))
   g.u.mem_write(PAT+t*1701,bytes.fromhex('0381')*128)
  print('scan MAX 32 lanes, 4096 locks',scan())
  assert g.mem(0x46060040,24)==b'\xff'*24
  assert pattern(g.ask)[0]==set(range(192))
  print('PASS 4096 p-locks in 128 steps cover all 64 + 128 slots')
 return n,count,pkt
a=probe(132);b=probe(135)
assert a[2]==b[2]
for k,name in enumerate(['64KiB mount poll','TDM packet']):
 print(name,'reduction %.2f%%'%(100-100*b[k]/a[k]))
 assert b[k]<a[k]
print('PASS identical full packet, lower CF instruction count')
