import bankemu as em,bridge as br,numpy as np
d=em.Disk();em.mark(d)
def data(n,seed):
 x=em.fixture(64+2*n);return x[:64]+bytes((v+seed)&255 for v in x[64:])
def pcm(x):return np.frombuffer(x[64:],dtype='>i2').astype('f')/32768
def name(k):return b'/'+k.encode()+b'\0'
def boot():
 global g,m,s,vis,out
 n=len(d.w);g=em.Emu(d,real=True);assert g.boot()[:2]==(4,2);assert len(d.w)==n
 m=br.new();s=m.s;m.block(br.frame(0).to_bytes())
 vis,out=br.monitor(m)
def sync():
 addr=g.symbols['dirty109']
 for j in range(1000):
  if (g.rd(addr)|g.rd(addr+4))==0:break
  br.sync(g,s,j&1)
 else:raise AssertionError('never clean')
 st=em.status(g.ask(124,em.STATUS));assert st[4]==st[5],st
def verify(slots):
 sync()
 r=g.ask(124,em.STATUS)
 assert int.from_bytes(r[45:49],'big')==sum(1<<(k-1) for k in slots)
 for k in range(1,65):
  x=slots.get(k)
  assert s.mem.r(br.DIR+4*(k-1))==(len(x[1])-64)//2 if x else not s.mem.r(br.DIR+4*(k-1)),k
  if x:
   em.fetch(g,name(x[0]),x[1])
   a=pcm(x[1])
   assert np.array_equal(a,br.as_float([s.mem.r(br.RAM+(k-1)*0x100000+4*l) for l in range(len(a))]))
def step(k,tr=True):
 p=br.ini.copy();p[1]=63+k;p[5]=63+k
 vis.clear();out.clear();m.block(br.frame(1,p,trig=tr).to_bytes());return out[-1][1]
def delete(k):
 assert g.ask(0x20,name(k))==b'\1'
 assert not g.ask(0x22,name(k))[0]
 assert not g.ask(0x30,name(k))[0]
def store(k,x):em.upload(g,x,name(k))
boot()
a,b,c,e,f,h=[data(505+i*50,i*7+1) for i in range(6)]
for k,x in zip('abc',[a,b,c]):store(k,x)
verify({1:('a',a),2:('b',b),3:('c',c)})
nw=len(d.w)
for bad in (b'/unknown\0',b'/\0',b'/',b'/a',b'',b'/b\0z'):
 assert g.ask(0x20,bad)[0]==0,bad
assert len(d.w)==nw
assert np.array_equal(step(2),pcm(b)[:32])
delete('b');verify({1:('a',a),3:('c',c)})
assert not np.any(step(2,False));assert not np.any(step(2));assert np.array_equal(step(3),pcm(c)[:32])
print('Erase active slot 02, 01/03 stable and exact, 02 silent, invalid edits rejected PASS')
boot();verify({1:('a',a),3:('c',c)})
assert np.array_equal(step(3),pcm(c)[:32])
n=len(d.w);t=em.reserve(g,name('c'),e)
assert g.ask(0x46,em.block(t,e[:128]))[0]
assert not g.ask(0x41,em.be(t,len(e)))[0]
assert len(d.w)==n;em.fetch(g,name('c'),c)
store('c',e);verify({1:('a',a),3:('c',e)})
assert not np.any(step(3,False));assert np.array_equal(step(3),pcm(e)[:32])
print('Partial transfer, 03 replaced in place with earlier hole, stale voice off, retrigger exact PASS')
store('d',f);store('a',h);store('c',b)
verify({1:('a',h),2:('d',f),3:('c',b)})
store('a',a);verify({1:('a',a),2:('d',f),3:('c',b)})
delete('d');delete('c');boot();store('c',h);verify({1:('a',a),3:('c',h)})
print('Reclaim freed slot, grow/shrink, re-upload same deleted name to 03 across restart with 02 empty PASS')
store('e',b);br.sync(g,s,0,corrupt=True);delete('e');store('f',f)
verify({1:('a',a),2:('f',f),3:('c',h)})
boot();verify({1:('a',a),2:('f',f),3:('c',h)})
print('Edit while TDM packet in flight, ACK retry, real storage driver, final reboot exact PASS')
