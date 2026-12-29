"""Exercise OS lock pool APIs, serializer, list builder, applier, real 101-slot mirror.
Supply only the virtual object's backing table and notification sink."""
from lab97 import *
assert (y/'cf/cf.bin').is_file()
assert bytes(u.mem_read(env['select97'],16)) in (y/'cf/cf.bin').read_bytes()
def snd(t):return kit+52+1163*t
def get16(p):return int.from_bytes(u.mem_read(p,2),'big')
def dump(p,n):return bytes(u.mem_read(p,n))
M=0x80074000
tab=0x80030000
tmp=0x80040000
back=0x80050000
lst=0x80060000
sz=24304
def clear(p):u.mem_write(p,b'\xff'*22256+bytes(2048))
def use(p):
 put(M,M+100);put(M+116,M+300);put(M+140,M+320)
 u.mem_write(M+300,b'\x4e\x75')
 u.mem_write(M+320,b'\x20\x3c'+struct.pack('>I',p)+b'\x4e\x75')
 u.ctl_remove_cache(M+300,M+350)
def write(t,step,slot,v):return call(0x4003ceee,M,t,step,slot,v)&255
def read(t,step,slot):return call(0x4003cdba,M,t,step,slot)&65535
def slot(r):return call(0x400dbcc4,r)
def locklist(t,j):
 u.mem_write(lst,bytes(1636))
 call(0x400d85e8,t,lst,back,snd(t)+48,j,j,0)
 n=rd(lst+8);assert n<=80
 return [(get16(lst+20+k*8),get16(lst+22+k*8)) for k in range(n)]
ids=[*range(333,341),*range(350,369)]
assert [slot(i) for i in ids]==list(range(109,120))+list(range(120,128))*2
st=[0,15,63,127]
clear(tab);use(tab)
for t in range(16):
 call(env['select97'],snd(t),0,t%4)
 for j in st:
  for k in (67,98):
   v=(1+(j+7*t+k)%126)<<8
   assert write(t,j,k,v)==1
   assert read(t,j,k)==v
print('Controls 128 normal filter and track FX locks written and read')
pool=dump(tab,sz)
ref=[row(snd(i)) for i in range(16)]
for t in range(16):
 for j in st:
  for r in ids:
   k=slot(r)
   assert write(t,j,k,0x1200)==0,(t,j,r)
   assert read(t,j,k)==65535
assert dump(tab,sz)==pool
assert ref==[row(snd(i)) for i in range(16)]
print('Insert IDs',ids,'-> slots 109..127. Native lock API rejected 1728 writes and returned unset. Table unchanged.')
clear(back)
u.mem_write(tmp,bytes(26000))
call(0x400de718,tmp,tab)
call(0x400de51e,back,tmp)
use(back)
for t in range(16):
 for j in st+[5]:
  want={k:(1+(j+t*7+k)%126)<<8 for k in (67,98)} if j in st else {}
  for k in (67,98):assert read(t,j,k)==want.get(k,65535),(t,j,k,read(t,j,k))
  assert dict(locklist(t,j))==want,(t,j,locklist(t,j))
  mirror=0x80003af0
  u.mem_write(mirror,bytes(16*202+128))
  call(0x400db092,t,lst,mirror)
  expect=bytearray(16*202+128)
  for k,v in want.items():struct.pack_into('>H',expect,34+202*t+k*2,v)
  assert dump(mirror,len(expect))==bytes(expect),(t,j,[(i,x,b) for i,(x,b) in enumerate(zip(dump(mirror,len(expect)),expect)) if x!=b][:18])
  assert row(snd(t))==ref[t]
print('OS pool save/load, lock lists, actual applier across 16 voices and clear steps, mirror and insert isolation PASS')
