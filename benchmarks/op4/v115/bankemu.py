"""HW113a from staged SysEx. No host MIDI API. Only virtual eMMC, no external files."""
from test_rx import *
import gc
FIRST=0x5dc000
STOP=0x5fc000
SIZE=(STOP-FIRST)*512
STATUS=b'TWIN109?'
ARM=b'TWIN109 ENABLE VERIFIED EMPTY 64M\x00'
NEXT=b'TWIN109+'
def status(r):
 assert len(r)==53 and r[:9]==b'\1TWIN109!',r
 return struct.unpack('>9I',r[9:45])
class Disk:
 def __init__(self):
  self.data=bytearray(SIZE)
  self.r=[];self.w=[];self.stop=None;self.corrupt=None
 def op(self,s,n,b):
  assert FIRST<=s<STOP and n%512==0 and 512<=n<=65536 and s+n//512<=STOP
  a=(s-FIRST)*512
  if b is None:
   self.r.append((s,n));return bytes(self.data[a:a+n])
  if self.stop==len(self.w):return -1
  assert type(b) is bytes and len(b)==n
  self.data[a:a+n]=b
  if self.corrupt==len(self.w):self.data[a]^=32
  self.w.append((s,n))
  return 0
class Emu(Rig):
 def __init__(self,d,real=False):
  self.media=d;super().__init__(drivers=real)
  self.u.mem_map(0x4e6df000,0x3000)
  assert self.rd(0x4002e466)==self.symbols['twin_poll']
  assert self.rd(0x4012095c)==self.symbols['twin_entry']
  assert self.rd(self.rd(0x468613e4)+42)==self.symbols['shown109']
  assert not any(self.mem(BANK,4096))
  if real:self.controller()
 def device(self,u,a,*args):
  if a not in (READ,FORBIDDEN[0]):return super().device(u,a,*args)
  sp=u.reg_read(K.UC_M68K_REG_A7)
  s,n,b=struct.unpack('>III',self.mem(sp+4,12))
  assert b==self.symbols['w'] and b%32==0
  r=self.media.op(s,n,None if a==READ else self.mem(b,n))
  if a==READ:u.mem_write(b,r);r=0
  u.reg_write(K.UC_M68K_REG_D0,r&0xffffffff)
 def controller(self):
  u=self.u
  u.mem_map(0xfc000000,0x100000)
  for a in (SEND,0x400015a0,0x400016d2,0x401325e4,0x401326aa,0x4000141a,0x4012baac):u.mem_write(a,b'\x4e\x75')
  u.hook_add(uc.UC_HOOK_CODE,self.device,begin=SEND,end=SEND)
  for a in (0x4012c662,0x4012c874):
   assert self.mem(a,2)==bytes.fromhex('f468')
   u.mem_write(a,b'\x4e\x71')
  self.wr(0x4461b6b4,1)
  self.wr(0x446478d0,1)
  def command(u,access,addr,size,value,*_):
   assert size==4 and value in (0x123a0036,0x193a0022),hex(value)
   wr=value==0x193a0022
   b=self.rd(0xfc045760 if wr else 0xfc045770);s=self.rd(0xfc0cc008)
   shape=self.rd(0xfc0cc004)
   assert b==self.symbols['w'] and shape&65535==512
   n=(shape>>16)*512
   r=self.media.op(s,n,self.mem(b,n) if wr else None)
   if not wr:u.mem_write(b,r)
   else:assert r==0
  u.hook_add(uc.UC_HOOK_MEM_WRITE,command,begin=0xfc0cc00c,end=0xfc0cc00c)
 def tick(self):
  u=self.u;u.mem_write(STACK,be(SENT))
  u.reg_write(K.UC_M68K_REG_SR,0x2000);u.reg_write(K.UC_M68K_REG_A7,STACK)
  u.emu_start(self.symbols['auto_read'],SENT,count=100000000)
  assert u.reg_read(K.UC_M68K_REG_PC)==SENT and u.reg_read(K.UC_M68K_REG_A7)==STACK+4,(hex(u.reg_read(K.UC_M68K_REG_PC)),hex(u.reg_read(K.UC_M68K_REG_A7)))
 def boot(self):
  n=len(self.media.w)
  for j in range(1024):
   self.tick()
   if self.rd(self.symbols['phase'])!=1:break
  else:raise AssertionError('stuck mount')
  assert n==len(self.media.w)
  return status(self.ask(124,STATUS))
 def provision(self):
  assert self.boot()[:2]==(1,0)
  assert not self.ask(0x40,be(100)+b'/a\0')[0]
  assert not self.ask(124,NEXT+be(0))[0]
  assert not self.ask(124,ARM[:-1])[0]
  assert not self.media.w
  assert status(self.ask(124,ARM))[:2]==(2,0)
  assert not self.ask(124,NEXT+be(1))[0]
  for i in range(1152):
   r=status(self.ask(124,NEXT+be(i)))
   assert r[2]==i+1 and r[3]==1152
   if i<1024:assert not self.media.w
  assert self.media.w==[(FIRST+(128-j)*1024-1,512) for j in range(128)]
  assert self.boot()[:2]==(4,2)
  print('Explicit activation only: 64 MiB checked BEFORE 128 label writes in descending order. PASS')
def mark(d):
 for i in range(128):
  b=be(0x54574431,i,0xffffffff-i);a=(i+1)*524288-512
  d.data[a:a+16]=b+be(zlib.crc32(b))
def check_image():
 print('HW113a',hashlib.sha256(CANDIDATE.read_bytes()).hexdigest())
 d=Disk();g=Emu(d,real=True)
 g.provision()
 assert not g.ask(124,ARM)[0]
 for j,(x,name) in enumerate([(orig(),b'/bass\0'),(fixture(480064),b'/max\0'),(fixture(66),b'/one\0')]):
  t=upload(g,x,name)
  n=len(d.w)
  assert g.ask(65,be(t,len(x)))==b'\1'+be(t,len(x)) and n==len(d.w)
  fetch(g,name,x)
  for i in (0,1):
   a=(j*2+i)*524288+512;assert d.data[a:a+len(x)]==x
  print('USB upload + mirrored readback + duplicate close',name,len(x),'PASS')
 del g;gc.collect()
 g=Emu(d,real=True);r=g.boot();assert r[:2]==(4,2) and r[4]==3,r
 fetch(g,b'/bass\0',orig());fetch(g,b'/max\0',fixture(480064));fetch(g,b'/one\0',fixture(66))
 print('Clean RAM, restored all 3 slots with no writes. Stock eSDHC CMD18/CMD25, reads',len(d.r),'writes',len(d.w),'PASS')
if __name__=='__main__':check_image()
