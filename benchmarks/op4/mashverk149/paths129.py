"""HW130 ColdFire and SHARC. No physical devices. Two independent virtual banks."""
from volume129 import *
import bankemu as em
class Both(Media):
 def __init__(self,active=True):
  super().__init__()
  self.twin=em.Disk()
  if active:em.mark(self.twin)
  for i,base in enumerate(R):
   h=be(0x43593138,1,base,EXT,zlib.crc32(self.get(ROOT,1)),N,513).ljust(508,b'\0')
   self.seed(base,h+be(zlib.crc32(h)))
 def op(self,s,n,payload):
  if em.FIRST<=s<em.STOP:
   if payload is not None:
    off=(s-em.FIRST)%1024
    assert off+n//512<=1023 and (off or n==512)
   return self.twin.op(s,n,payload)
  return super().op(s,n,payload)
 def counts(self):return len(self.writes),len(self.twin.w)
def drain(g,x):
 for j in range(160000):
  if g.mem(g.symbols['dirty109'],8)==bytes(8):return
  sync(g,x.s,j&1)
 raise AssertionError('TWIN acknowledgement')
def boot(d,cls=Unit):
 g=cls(d);x=new();init=d.counts()
 for j in range(1200):
  g.tick()
  st=g.rd(g.symbols['phase'])
  if st!=1:break
 drain(g,x)
 info=g.mount(x)
 assert info[0]==6 and d.counts()==init,(info,d.counts(),init)
 return g,x
def items(g,folder):
 r=g.ask(16,folder.encode()+b'\0\xf0\xf7\xf0')
 out={}
 while r:
  assert len(r)>=11 and r[8]==0 and r[9] in b'DF'
  name,r2=r[10:].split(b'\0',1)
  assert name and name not in out
  out[name]=(chr(r[9]),rig.val(r[:4]),rig.val(r[4:8]))
  r=r2
 return out
def send(g,x,path,buf,wave=True):
 end=be(len(buf))+path.encode()+b'\0'
 a=g.ask(64,end)
 assert a[0]==1,(path,a)
 t=rig.val(a[1:])
 for off in range(0,len(buf),32768):
  part=buf[off:off+32768];payload=rig.block(t,part,off)
  assert g.ask(70,payload)==b'\1'+be(t,len(part),off)
 end=be(t,len(buf))
 ack=g.ask(65,end)
 if wave:
  assert ack=='ignored',ack
  ack=finish(g,x)[0][5:]
 else:drain(g,x)
 assert ack==b'\1'+end,ack
 n=g.d.counts()
 assert g.ask(65,end)==ack and n==g.d.counts()
 assert g.ask(34,path.encode()+b'\0')==b'\1'+be(zlib.crc32(buf),len(buf))
def checks():
 d=Both();g,x=boot(d)
 assert items(g,'/')=={b'CYCLE':('D',0,0),b'TWIN':('D',0,0)}
 assert not items(g,'/TWIN') and not items(g,'/CYCLE/')
 print('PASS Transfer root, subfolders, padded read-directory requests')
 w=wav(1)[1];s=em.fixture(610);v=wav(5)[1]
 send(g,x,'/CYCLE/All Waves',w)
 check(x,0,10000,w)
 assert d.counts()==(2,0)
 send(g,x,'/TWIN/All Waves',s,False)
 assert d.counts()==(2,4)
 em.fetch(g,b'/TWIN/All Waves\0',s)
 assert items(g,'/CYCLE')=={b'All Waves':('F',zlib.crc32(w),len(w))}
 assert items(g,'/TWIN/')=={b'All Waves':('F',zlib.crc32(s),len(s))}
 assert not g.ask(48,b'/CYCLE/All Waves\0')[0]
 print('PASS same plain name across banks, isolated CRC and data')
 send(g,x,'/CYCLE/WT003-12606-Swarm',wav(52)[1])
 send(g,x,'/CYCLE/Bowed Lowed',v)
 assert g.status()[4]==3
 check(x,1,10000,v);check(x,2,12606,wav(52)[1])
 send(g,x,'/CYCLE/Bowed Lowed',w)
 check(x,1,10000,w)
 assert g.status()[4]==3
 assert g.ask(34,b'/WT002-10000-Bowed Lowed\0')[0]
 print('PASS numbered import, free slot in gap, same-name update, old HW128 key')
 n=d.counts()
 for k in [b'/Unrouted',b'/transfers-261228/Test',b'/CYCLE/a/b',b'/CYCLE/../TWIN/Name',b'/TWIN/..',b'/TWIN//x',b'/TWIN/',b'/CYCLE/WT999-10000-No',b'/CYCLE/WT000-10000-No',b'/CYCLE/WT001-09999-Wrong',b'/CYCLE/'+b'N'*52,b'/TWIN/'+b'N'*64,b'/Other/WT001-10000-Name',b'/TWIN\\hi',b'/cycle/Name',b'/TWIN/ab\0cd']:
  assert g.ask(64,be(len(w))+k+b'\0')[0]==0,k
 for k in [b'/TWIN',b'/CYCLE',b'/CYCLE/Missing',b'/All Waves',b'/other/All Waves',b'/TWIN/../All Waves']:
  assert not g.ask(32,k+b'\0')[0]
 for sz in (64,66,4159,4161,262210,0xffffffff):
  assert not g.ask(64,be(sz)+b'/CYCLE/Test\0')[0]
 for sz in (0,64,65,67,480066):
  assert not g.ask(64,be(sz)+b'/TWIN/Test\0')[0]
 assert d.counts()==n
 print('PASS wrong path, malformed tag, oversize, partial frames, delete isolation')
 send(g,x,'/TWIN/WT002-10000-PERC',v,False)
 send(g,x,'/TWIN/Keep',s,False)
 assert g.ask(32,b'/TWIN/All Waves\0')==b'\1'
 drain(g,x)
 assert g.rd(g.bss+2*76+4)==len(s)
 send(g,x,'/TWIN/Reused',w,False)
 assert g.rd(g.bss+4)==len(w)
 send(g,x,'/TWIN/Keep',w,False)
 assert g.rd(g.bss+2*76+4)==len(w)
 assert d.counts()[0]==n[0]
 assert len(items(g,'/CYCLE'))==3
 saved=[items(g,f) for f in ('/','/CYCLE','/TWIN')]
 h,y=boot(d)
 assert saved==[items(h,f) for f in ('/','/CYCLE','/TWIN')]
 assert h.status()[4:9]==(3,0,0,0,3)
 for name,buf in [('Keep',w),('WT002-10000-PERC',v),('Reused',w)]:em.fetch(h,('/TWIN/'+name+'\0').encode(),buf)
 check(y,0,10000,w);check(y,1,10000,w);check(y,2,12606,wav(52)[1])
 assert h.rd(h.symbols['ready_count'])==3
 print('PASS TWIN delete/reuse/replace, stable IDs, both banks and SHARC after reboot',d.counts())
 a=Both(False);u,z=boot(a)
 assert not u.ask(64,be(len(s))+b'/TWIN/bass\0')[0]
 assert not u.ask(32,b'/TWIN/bass\0')[0] and not a.twin.w
 for _ in range(1152):
  u.tick()
  if u.rd(u.symbols['checked147']):break
 assert u.rd(u.symbols['checked147']) and not a.twin.w
 send(u,z,'/CYCLE/Loose',w)
 assert not a.twin.w
 print('PASS missing TWIN markers -> scan only, CYCLE unaffected')
if __name__=='__main__':checks()
