from bankemu import *
# Unknown drive, absent card, interrupted activation, out of order requests.
d=Disk();g=Emu(d)
g.wr(0x4461b68c,0)
assert g.boot()[:2]==(0,0) and not d.r and not d.w
g.wr(0x4461b68c,1);g.wr(0x4461b6b0,48340991)
assert g.boot()[:2]==(5,0) and not d.r and not d.w and g.ask(124,ARM)[0]==0
print('No eMMC or unexpected size, no I/O PASS')
d.data[-512]=5
g=Emu(d)
assert g.boot()[:2]==(1,0)
assert g.ask(124,ARM)[0]
for i in range(1023):assert g.ask(124,NEXT+be(i))[0]
assert not g.ask(124,NEXT+be(1023))[0] and not d.w
print('Foreign data in last sector aborted initialisation, zero writes PASS')
d.data[-512]=0;g=Emu(d)
assert g.boot()[:2]==(1,0) and g.ask(124,ARM)[0]
for i in range(1101):assert g.ask(124,NEXT+be(i))[0]
assert len(d.w)==77
d.w.clear()
g=Emu(d);assert g.boot()[:2]==(1,0) and not d.w
assert not g.ask(64,be(66)+b'/tmp\0')[0] and g.ask(124,ARM)[0]
for i in range(1152):assert g.ask(124,NEXT+be(i))[0]
assert len(d.w)==51 and g.boot()[:2]==(4,2)
print('Disconnect during provisioning, new power-up stays disabled, explicit resume, no duplicate labels PASS')
one=fixture(200);mid=fixture(66008);last=fixture(222)
upload(g,one,b'/one\0');upload(g,mid,b'/two\0');upload(g,last,b'/three\0')
a=1048576
for j in (1,0):
 d.data[a+j*524288+580]^=1
 g=Emu(d);r=g.boot();assert r[:2]==(4,3) and r[4]==2+j,r
 fetch(g,b'/one\0',one);fetch(g,b'/three\0',last)
 if j:fetch(g,b'/two\0',mid)
 else:
  assert g.ask(0x22,b'/two\0')[0]==0
  assert g.rd(g.bss+76+4)==0 and g.mem(BANK+len(one),len(last))==last
 assert g.ask(64,be(66)+b'/new\0')[0]==0
 assert g.rd(g.bss+2*76+4)==len(last)
print('CRC failure: mirror fallback and two bad copies -> silent slot; following slot 03 unchanged, appends blocked PASS')
del g;gc.collect()
# One permanent sample followed by six writes: two pages of data + directory, twice.
base_image=bytes(d.data[:a]);base_tail=bytes(d.data[3*a:])
d.data[2*a:3*a]=bytes(a)
for mode in ['stop','corrupt']:
 for i in range(6):
  d.stop=d.corrupt=None;d.w.clear()
  d.data[a:2*a]=bytes(a);mark(d)
  g=Emu(d)
  assert g.boot()[:2]==(4,2)
  setattr(d,mode,i)
  t=reserve(g,b'/two\0',mid)
  for k in range(0,len(mid),32768):
   x=mid[k:k+32768]
   assert g.ask(70,block(t,x,k))[0]
  assert not g.ask(65,be(t,len(mid)))[0]
  assert g.ask(34,b'/two\0')[0]==0
  assert d.data[:a]==base_image and d.data[3*a:]==base_tail
  g=Emu(d);r=g.boot()
  fetch(g,b'/one\0',one)
  if r[4]==2:fetch(g,b'/two\0',mid)
  else:assert r[4]==1 and not g.ask(34,b'/two\0')[0]
  del g;gc.collect()
 print(mode,'at all six write boundaries, failed close never ACKed, old sample intact; optional new slot verified PASS')
