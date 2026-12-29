from fixture130 import *
import time
print(rig.CANDIDATE,hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest())
d=Both();seed(d)
raw=[]
for k in range(75):
 tag,pcm=wav(k+1);raw.append((tag,pcm))
 h=(be(0x57483138,k,1,len(pcm),zlib.crc32(pcm),zlib.crc32(d.get(ROOT,1)))+tag.encode()).ljust(508,b'\0')
 d.seed(slot(0,k),h+be(zlib.crc32(h)))
 d.seed(start(0,k),pcm+bytes(-len(pcm)%512))
g=Unit(d);x=new();n=0;polls=0;last=-1;ti=time.time()
ctrl=0x4689f200
groups=[]
for tr in [12,13,14,15]:
 groups+=[0x0fff,tr,64,64,11000,11000,0,127,0,127,5]+[0]*13
g.u.mem_write(ctrl,be(2,4,*groups))
headers={}
for i in range(1800):
 g.tick();polls+=1
 while g.mem(g.symbols['dirty109'],8)!=bytes(8) or g.rd(g.symbols['wt_job'])==1:
  sync(g,x.s,n&1)
  tag=g.rd(0x4e6e0120+(n&1)*2048)
  headers[hex(tag)]=headers.get(hex(tag),0)+1
  n+=1
  assert n<100000
 r=g.rd(g.symbols['ready_count'])+g.rd(g.symbols['wt_count'])
 if r!=last and (r%10==0 or r in (64,139)):
  print('published',r,'blocks',n,'polls',polls,'wall',round(time.time()-ti,1),flush=True);last=r
 if g.rd(g.symbols['cy']+196608+512)==6:break
assert g.status()[4:9]==(75,0,0,0,3) and g.rd(g.symbols['ready_count'])==64
assert d.counts()==(0,0)
for k,(tag,pcm) in enumerate(raw):
 check(x,k,int(tag[6:11]),pcm)
 rec=g.mem(0x468a0000+72*k,72)
 assert rec[:8]==be(len(pcm),zlib.crc32(pcm))
 assert rec[8:].split(b'\0')[0]==tag.encode()
assert len(items(g,'/TWIN'))==64 and len(items(g,'/CYCLE'))==75
for k in range(64):
 src=em.fixture(113488+(48 if k==63 else 0))
 src=np.frombuffer(src[64:],'>i2').astype('f')/32768
 assert x.s.mem.r(e.DIR+4*k)==len(src)
 a=np.fromiter((x.s.mem.r(e.RAM+1048576*k+4*j) for j in range(len(src))),dtype='<u4').view('<f4')
 assert np.array_equal(a,src)
print('PASS CYCLE 75 prepared WAVs, TWIN 64 fixtures, all PCM, no writes. Blocks',n,'polls',polls,'link-only seconds',n/1500)

print('Headers',headers);assert headers.get('0xa54b44',0)>n//5
