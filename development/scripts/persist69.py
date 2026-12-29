"""Use a fresh emulator instance for the restore, including HW68 lanes."""
from op4_coldfire import *
from pages69 import equalizer
from random import Random
import sys
which=sys.argv[1]
folder=Path('../builds/HW69/checks')
seed=Random(692021)
image=0x80030000
size=10752
keys=[kit+52+1163*i for i in range(16)]
for n in range(5):
 f=folder/('pulse-kit%d.bin'%n)
 def word():return seed.randrange(128)<<8
 def lane(t):
  a=[word(),word(),word(),67<<8,word(),(t%2)<<8,0x2300,seed.randrange(32767)]
  b=[seed.randrange(8)<<8,seed.randrange(1,17)<<8,word(),word(),seed.randrange(65536),seed.randrange(65536),((t+1)%2)<<8,word()]
  return a+(b if n else [1280,4096,0,1280,0x3333,0x3333,256,0])
 expected=[lane(i) for i in range(16)]
 eq=[[word() for _ in range(8)] for t in keys]
 if which=='save':
  for t,key in enumerate(keys):
   u.mem_write(key+222,bytes([10,7]))
   for j,v in enumerate(expected[t]):call(env['ext_set'],key,j,v)
   for j,(_,__,slot,*_) in enumerate(equalizer):u.mem_write(key+20+2*slot,struct.pack('>H',eq[t][j]))
  u.mem_write(kit+18660+140,bytes([n*19,0]))
  call(0x400dde44,image,kit,0)
  f.write_bytes(bytes(u.mem_read(image,size)))
 else:
  u.mem_write(image,f.read_bytes())
  call(0x400ddc52,kit,image)
  assert u.mem_read(kit+18660+140,1)==bytes([n*19])
  for t,key in enumerate(keys):
   assert bytes(u.mem_read(key+222,2))==bytes([10,7])
   got=[call(env['ext_get'],key,j)&65535 for j in range(16)]
   assert got==expected[t],(n,t,got,expected[t])
   for j,(_,__,slot,*_) in enumerate(equalizer):assert rd(key+20+2*slot)>>16==eq[t][j],(n,t,slot)
 print(which,n,'PASS')
print('MOD + pulse + PULTEC + DIFF',which,'PASS')
