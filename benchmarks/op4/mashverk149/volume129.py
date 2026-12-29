"""Exercise only the locally packed HW130 firmware. Virtual disk backed by sparse Python pages."""
from route129 import *
import unicorn as uc,unicorn.m68k_const as K
import gc
A,B,EXT,N=0x6a0000,0x6b2000,65793,48340992
ROOT=0x600000;R=(A,B)
GET=b'CY128GET';CHK=b'CY128CHK';PG=b'CY128PG+';ARM=b'CY128 ENABLE VERIFIED X2\0'
def slot(b,k):return R[b]+1+k
def start(b,k):return R[b]+129+k*513
def legacy(image_size=128<<20):
 directory=b'SMP1'+bytes(4092)
 r=1;h=0
 for x in directory:r+=x;h+=r
 c=(h<<16^r)&0xffffffff
 magic=0x444e3251
 return be(magic,0,image_size,c,0xffffffff^magic^image_size^c).ljust(512,b'\0')+directory
class Media:
 def __init__(self):
  self.pages={};self.reads=[];self.writes=[];self.fault=None;self.twin=None
  self.seed(ROOT,legacy())
 def seed(self,s,b):
  assert len(b)%512==0
  for i in range(len(b)//512):self.pages[s+i]=b[512*i:512*i+512]
 def clone(self):
  m=Media();m.pages=self.pages.copy();m.twin=self.twin;return m
 def get(self,s,m):
  return b''.join(self.pages.get(i,bytes(512)) for i in range(s,s+m))
 def op(self,s,n,payload):
  assert 0<n<=65536 and n%512==0
  m=n//512;wr=payload is not None
  if 0x5dc000<=s<0x5fc000:
   assert not wr
   return self.twin.op(s,n,None) if self.twin else bytes(n)
  assert any(x<=s and s+m<=x+EXT for x in R) or (s,m) in [(ROOT,1),(ROOT+1,8)],(hex(s),m)
  if wr:
   assert s>=A and len(payload)==n
   self.writes.append((s,m))
  else:self.reads.append((s,m))
  fault=self.fault(wr,s,m) if self.fault else None
  if fault=='fail':return -1
  if wr:
   if fault=='tear':
    self.seed(s,payload[:n//2]+self.get(s,m)[n//2:]);return -1
   if fault=='corrupt':payload=bytes([payload[0]^1])+payload[1:]
   self.seed(s,payload);return 0
  return self.get(s,m)
class Unit(rig.Rig):
 def __init__(self,d,drivers=False):
  self.d=d
  super().__init__(drivers=drivers)
  if not any(a<=0x800052a0<=b for a,b,_ in self.u.mem_regions()):self.u.mem_map(0x80005000,4096)
  self.u.mem_map(0x4e6df000,0x3000)
  self.u.mem_write(ui['wr_poll'],bytes.fromhex('70004e75'))
  if drivers:self.controller()
 def device(self,u,pc,*args):
  if pc not in (rig.READ,rig.FORBIDDEN[0]):return super().device(u,pc,*args)
  s,n,a=struct.unpack('>III',self.mem(u.reg_read(K.UC_M68K_REG_A7)+4,12))
  assert a==self.symbols['cy' if s>=ROOT else 'w'] and not a%32,(hex(a),hex(s))
  res=self.d.op(s,n,None if pc==rig.READ else self.mem(a,n))
  if type(res)==bytes:u.mem_write(a,res);res=0
  u.reg_write(K.UC_M68K_REG_D0,res&0xffffffff)
 def tick(self):
  u=self.u;u.mem_write(rig.STACK,be(rig.SENT,0))
  u.reg_write(K.UC_M68K_REG_SR,0x2000);u.reg_write(K.UC_M68K_REG_A7,rig.STACK)
  u.emu_start(self.symbols['twin_poll'],rig.SENT,count=100000000)
  assert u.reg_read(K.UC_M68K_REG_PC)==rig.SENT and u.reg_read(K.UC_M68K_REG_A7)==rig.STACK+4
 def status(self,cmd=GET):
  out=self.ask(124,cmd)
  assert out[:9]==b'\1CY128OK!' and len(out)==53,(cmd,out)
  return struct.unpack('>11I',out[9:])
 def mount(self,x=None):
  n=len(self.d.writes);r=len(self.sent);transfers=0
  for i in range(3000):
   self.tick()
   if self.rd(self.symbols['wt_job'])==1:
    assert x is not None
    for j in range(1600):
     sync(self,x.s,j&1);transfers+=1
     if self.rd(self.symbols['wt_job'])==2:break
    else:raise RuntimeError('no ACK')
   if self.rd(self.symbols['cy']+196608+512) in (1,6,7):break
  else:raise RuntimeError('mount stalled')
  assert n==len(self.d.writes) and r==len(self.sent)
  self.ticks=i+1;self.transfers=transfers
  return self.status()
 def enable(self):
  assert self.mount()[0]==1
  assert self.ask(124,ARM)[0]==0
  st=self.status(CHK);assert st[:3]==(2,0,1030)
  for j in range(st[2]):
   st=self.status(PG+be(j))
   assert st[1]==j+1
  assert st[0]==3 and self.status(ARM)[0]==6
  assert self.d.writes==[(A,1),(B,1)]
 def controller(self):
  u=self.u;u.mem_map(0xfc000000,0x100000)
  for a in (rig.SEND,0x400015a0,0x400016d2,0x401325e4,0x401326aa,0x4000141a,0x4012baac):u.mem_write(a,bytes.fromhex('4e75'))
  u.hook_add(uc.UC_HOOK_CODE,self.device,begin=rig.SEND,end=rig.SEND)
  for a in (0x4012c662,0x4012c874):
   assert self.mem(a,2)==bytes.fromhex('f468')
   u.mem_write(a,bytes.fromhex('4e71'))
  self.wr(0x4461b6b4,1);self.wr(0x446478d0,1)
  def command(u,access,addr,size,value,*_):
   assert size==4 and value in (0x123a0036,0x193a0022)
   wr=value==0x193a0022
   b=self.rd(0xfc045760 if wr else 0xfc045770);s=self.rd(0xfc0cc008)
   shape=self.rd(0xfc0cc004)
   assert b==self.symbols['cy' if s>=ROOT else 'w'] and shape&65535==512
   n=(shape>>16)*512
   v=self.d.op(s,n,self.mem(b,n) if wr else None)
   if not wr:u.mem_write(b,v)
   else:assert v==0
  u.hook_add(uc.UC_HOOK_MEM_WRITE,command,begin=0xfc0cc00c,end=0xfc0cc00c)
def wav(j):
 f=files[j-1] if j<=75 else files[51] if j==128 else files[0]
 return f'WT{j:03d}'+f.stem[5:],reader(f)
def trial():
 d=Media();g=Unit(d)
 print('device',rig.CANDIDATE,flush=True)
 g.enable();print('complete scan and explicit enable',g.status(),flush=True)
 x=new();name,a=wav(52);upload(g,x,name,a);print('uploaded',g.status(),d.writes[-6:])
 gg=Unit(d);xx=new();print('cold',gg.mount(xx))
 check(xx,51,12606,a)
 assert gg.status()[4]==1
 print('PASS')
if __name__=='__main__':trial()
