"""Exercise op 0x20 and actual SHARC ACKs against virtual media. No physical device."""
from paths129 import *
from upgrade129 import old
def meta(g,k):return g.mem(g.symbols['wt']+72*k,72)
def erase(g,x,name,k,drop=False,interleave=False):
 pre=g.d.counts();total=g.status()[4]
 mask=g.rd(g.symbols['wt_used']);oldsize=int.from_bytes(meta(g,k)[:4],'big')
 assert x.s.mem.r(0x200e8c00+8*k) and oldsize
 r=g.ask(32,b'/CYCLE/'+name.encode()+b'\0')
 seq=g.seq&65535
 assert r=='ignored',r
 assert g.d.counts()==(pre[0]+2,pre[1])
 assert sorted(g.d.writes[-2:])==[(slot(0,k),1),(slot(1,k),1)]
 assert g.rd(g.symbols['wt_job'])==1
 if interleave:
  assert not g.ask(32,b'/TWIN/Lead\0')[0]
  assert not g.ask(32,b'/CYCLE/Lead\0')[0]
  assert not g.ask(64,be(4160)+b'/CYCLE/New\0')[0]
  assert g.status()[4]==total
 for j in range(20):
  sync(g,x.s,j&1,8 if j%4<2 else 0,corrupt=drop and j==0)
  if drop and j<7:assert g.rd(g.symbols['wt_job'])==1
  if g.rd(g.symbols['wt_job'])==2:break
 else:raise AssertionError('missing ACK')
 n=len(g.sent);g.tick()
 assert len(g.sent)==n+1
 wire=g.sent[-1];msg=decode87(wire[6:-1])
 assert packet(msg)==wire and msg[2:]==struct.pack('>HBB',seq,0xa0,1),msg
 assert g.status()[4]==total-1 and g.rd(g.symbols['wt_used'])==mask-oldsize
 assert g.ask(5)[5:9]==be((129-total)*262208)
 assert not x.s.mem.r(0x200e8c00+8*k) and meta(g,k)==bytes(72)
 assert not g.ask(34,b'/CYCLE/'+name.encode()+b'\0')[0]
 assert g.d.counts()==(pre[0]+2,pre[1])
def test():
 print(rig.CANDIDATE.name,hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest())
 d=Both();w=wav(1)[1]
 with old():
  a,y=boot(d)
  for k,name in [(1,'Left'),(2,'Lead'),(3,'Right'),(128,'Edge')]:
   upload(a,y,'WT%03d-10000-%s'%(k,name),w)
 g,x=boot(d)
 send(g,x,'/TWIN/Lead',w,False)
 s=items(g,'/TWIN')
 before=[meta(g,j) for j in (0,2,127)]
 assert g.status()[4]==4
 for name in [b'/Lead',b'/WT002-10000-Lead',b'/CYCLE',b'/CYCLE/',b'/CYCLE/../Lead',b'/CYCLE/WT002-10000-Wrong',b'/CYCLE/lead',b'/CYCLE/Lead\0Other',b'/CYCLE/Lead/x',b'/OTHER/Lead',b'/CYCLE//Lead']:
  n=d.counts();assert not g.ask(32,name+b'\0')[0] and d.counts()==n
 print('PASS unknown paths, traversal, stale tag, embedded terminator and root aliases refused')
 erase(g,x,'Lead',1,True,True)
 assert items(g,'/TWIN')==s and [meta(g,j) for j in (0,2,127)]==before
 assert not g.ask(32,b'/CYCLE/Lead\0')[0]
 em.fetch(g,b'/TWIN/Lead\0',w)
 for j in (0,2,127):check(x,j,10000,w)
 print('PASS overlapping requests, lost packet, reply only after SHARC ACK, unaffected same name in TWIN')
 h,z=boot(d)
 assert h.status()[4:9]==(3,0,0,0,3) and not z.s.mem.r(0x200e8c08)
 assert items(h,'/CYCLE')==items(g,'/CYCLE') and items(h,'/TWIN')==s
 assert [meta(h,j) for j in (0,2,127)]==before
 send(h,z,'/CYCLE/New',wav(5)[1]);check(z,1,10000,wav(5)[1])
 assert [meta(h,j) for j in (0,2,127)]==before
 erase(h,z,'Edge',127)
 erase(h,z,'Left',0)
 send(h,z,'/CYCLE/WT128-10000-Last',w)
 send(h,z,'/CYCLE/First',w)
 check(z,0,10000,w);check(z,127,10000,w)
 print('PASS cold start and reuse of slots 2, 128 and 1 with fixed neighbors')
 send(h,z,'/CYCLE/WT001-10000-Double',w)
 send(h,z,'/CYCLE/WT002-10000-Double',w)
 assert not h.ask(32,b'/CYCLE/Double\0')[0]
 erase(h,z,'WT002-10000-Double',1)
 assert b'Double' in items(h,'/CYCLE') and meta(h,0)[20:27]==b'Double\0'
 print('PASS duplicate titles require unambiguous key')
 for name,k in [('Double',0),('Right',2),('Last',127)]:erase(h,z,name,k)
 assert not items(h,'/CYCLE') and h.status()[4]==0
 r,u=boot(d)
 assert r.status()[4:9]==(0,0,0,0,3) and items(r,'/TWIN')==s
 send(r,u,'/CYCLE/Restored',w)
 check(u,0,10000,w)
 print('PASS delete entire bank in sequence, reboot empty and upload again')
if __name__=='__main__':test()
