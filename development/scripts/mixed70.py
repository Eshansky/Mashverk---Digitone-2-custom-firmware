"""One mixed kit with an edited gate, filter and MOD on every sound."""
from op4_coldfire import *
from random import Random
rng=Random(170)
def key(base,t):return base+52+t*1163
def snapshot(base,t):
 a=key(base,t)
 return (bytes(u.mem_read(a+22,48)),bytes(u.mem_read(a+70,80)),bytes(u.mem_read(a+152,72)),
         bytes(u.mem_read(a+356,18)),[call(env['ext_get'],a,j)&65535 for j in range(20)])
def kitdata(a):return [snapshot(a,i) for i in range(16)]
for t,machine in enumerate([0,1,2,3,14,5,11,12,6,7,8,9,10,13,6,13]):
 a=key(kit,t)
 for j in range(3):
  u.mem_write(a+22+16*j,struct.pack('>8H',0x7000,0x100,0x4000,(25+(t+j*9)%40)<<8,0x100,0,0,0x5000))
 for j in range(25,100):
  if j!=65:u.mem_write(a+20+2*j,bytes([rng.randrange(128),rng.randrange(256) if j<=64 else 0]))
 u.mem_write(a+220,rng.randbytes(2)+bytes([machine,7]))
 u.mem_write(a+356,rng.randbytes(18))
 v=[0,256,64<<8,(t+66)<<8,60<<8,256,0x2300,32766,5<<8,16<<8,0,5<<8,(t*8)<<8,0,256,127<<8]+[rng.randrange(65536) for _ in range(4)]
 for j,w in enumerate(v):call(env['ext_set'],a,j,w)
expected=kitdata(kit)
tmp=0x80040000;copy=0x80050000
call(0x40134490,copy,kit,23921)
assert kitdata(copy)==expected
assert call(0x400dde44,tmp,copy,0)&255
call(0x401344d8,copy,0,23921)
assert call(0x400ddc52,copy,tmp)&255
for t in range(16):
 for part,(orig,loaded) in enumerate(zip(expected[t],snapshot(copy,t))):
  assert orig==loaded,(t,part,orig,loaded)
print('16 tracks, 14 synth types, copy and reload with 3 LFOs, SYN, FLTR, ARP, MOD, Gate PASS')
