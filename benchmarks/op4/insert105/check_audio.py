"""Compare actual generator output against the HW102 section before packaging."""
from acoustic import *
ref=TEST.parent/'insert102'
a=simc.CSim(sf.image_from_sec7((ref/'cf/op4.bin').read_bytes()))
b=fresh()
for t in range(16):a.mem.w(d.z.P.BUFFERS+4*t,0x284000+128*t)
rng=np.random.default_rng(173)
def command(i,j):
 mode=(i+j//512)%4
 if mode==0:return 0
 if mode==1:return (0xb053,0xff0d,0xb071,0xf0d0)[i//4]
 if mode==2:
  param=([22,16,32,54,23,5,0,96],[127]*8,[0]*7+[127],[73,62,16,82,77,125,14,(j//8)%128])[i//4]
  tag=0x4100
 else:
  param=[10+i,45,(64,85,127,31)[i//4],32,0,(i//4)%2,80,76]
  tag=0x7100
 return tag|((j%8)<<9)|param[(j+7)%8]
total=0
for j in range(2048):
 x=rng.uniform(-.4,.4,(16,32)).astype('<f4')
 v=[command(i,j) for i in range(16)]
 l=render(a,v,x); r=render(b,v,x)
 assert np.isfinite(r).all()
 other=np.array([w>>12!=4 for w in v]);total+=int(other.sum())*32
 assert np.array_equal(l[other].view('u4'),r[other].view('u4')),(j,np.where(l.view('u4')!=r.view('u4'))[0][:4])
assert total==786432
print('HW102 vs HW105, 16 voices with effect switches,',total,'bit-identical bypass/shift/reverse samples PASS')
for j in range(32):
 x=rng.uniform(-.4,.4,(16,32)).astype('<f4')
 v=[(0x5100 if i%2 else 0x6100)|((j%8)<<9)|127 for i in range(16)]
 assert np.array_equal(x.view('u4'),render(b,v,x).view('u4'))
print('Stale IDs pass dry PASS')
