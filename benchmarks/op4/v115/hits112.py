from live105 import *
print('Image',hashlib.sha256(file.read_bytes()).hexdigest())
F=0x80005e60
def start():
 initialize()
 for i in range(16):
  put(0x80005308+4*i,i)
  u.mem_write(snd(i)+222,b'\x0f' if i<15 else b'\x01')
def apply(mask,mode=0,rate=1,p=64,v=0,mx=64,x=64*256,z=64*256,chk=False):
 half(F+34,mask)
 for i in range(16):
  for j,k in [(32,x),(40,z),(42,mx<<8),(44,v<<8),(45,p<<8),(47,mode<<8),(48,(rate-1)<<11)]:
   half(F+168+146*i+2*j,k)
 if chk:
  old=bytes(u.mem_read(F,2688));backup=bytes(u.mem_read(kit,52+16*1163))
 transmit()
 if chk:
  after=bytes(u.mem_read(F,2688))
  changed={i for i,(a,b) in enumerate(zip(old,after)) if a!=b}
  allowed={168+146*i+2*j+k for i in range(15) for j in (32,40,42,65) for k in range(2)}
  assert changed<=allowed, sorted(changed-allowed)
  assert backup==bytes(u.mem_read(kit,len(backup)))
 return [tuple(r16(F+168+146*i+2*j) for j in (32,40,42)) for i in range(16)]
if __name__=='__main__':
 start()
 assert apply(65535,chk=True)==[(16384,)*3]*16
 for rate in range(1,17):
  apply(1)
  for i in range(rate*2+1):
   o=apply(1,64,rate)
   assert o[0][2]==32512*((i//rate)%2),(rate,i,o[0])
 print('ALT 1..16 hits per group, full cycle and wrap PASS')
 put(0x80005308+4*4,0);put(0x80005308+4*5,0)
 apply(65535)
 a=apply(0x8011,64,v=127,chk=True)
 assert a[0]==a[4] and a[0][2]==0 and a[15]==(16384,)*3,a
 b=apply(34,64,v=127,chk=True)
 assert b[0]==a[0] and b[4]==a[4] and b[5][2]==32512 and b[1][2]==0,b
 c=apply(0,0,v=0,chk=True)
 assert b==c
 print('One choice per chord and track. Prior tails held, unrelated track, frame and kit intact PASS')
 for p in (0,127,0,127):
  assert apply(1,127,16,p,mx=91)[0][2]==(91<<8 if p else 0)
 apply(1)
 rows=[apply(1,127,4,64,v=127,x=16384,z=18048)[0] for i in range(1200)]
 assert all(len(set(x[2] for x in rows[i:i+4]))==1 for i in range(0,len(rows),4))
 yes=sum(x[2]>0 for x in rows[::4])
 assert 110<yes<190,yes
 assert all(abs(x-16384)<=64 and z-x==1664 for x,z,m in rows)
 ds=[x-16384 for x,z,m in rows]
 assert min(ds)<-60 and max(ds)>60
 print('PRB endpoints, 50% selected',yes,'of 300 groups, VAR offset range in 1/256 st',min(ds),max(ds),'PASS')
 for i in range(30):
  x,z,m=apply(1,0,v=127,x=0,z=32512)[0]
  assert 0<=x<=64 and 32512-64<=z<=32512
 print('Pitch clamps PASS')
 import bridge as br, restart
 import numpy as np
 first=br.fixture(64+226);second=br.fixture(64+222)
 second=second[:64]+bytes(c^0x51 for c in second[64:])
 g,m,s,(a,b)=restart.dry_restart([first,second])
 vis,out=br.monitor(m)
 assert not np.array_equal(a[:32],b[:32])
 for mode,p,expect in [(0,0,64),(64,0,0),(64,0,127),(127,0,0),(127,127,64),(0,0,64)]:
  x,z,mix=apply(1,mode,p=p)[0]
  assert mix==expect*256
  f=br.frame(1)
  for k,q in [(32,x),(40,z),(42,mix)]:f.param(0,k,q)
  m.block(f.to_bytes())
  err=max(abs(out[-1][1]-(a[:32]*(127-expect)+b[:32]*expect)/127))
  assert err<2e-7,(mode,p,err)
 print('ColdFire MIX/ALT/PRB -> SHARC real two-slot playback, error <2e-7 PASS')
