from build95 import BASE,CANDIDATE,BASE_SHA,load,OUT,sha256
from dnfw.mods import platform
import anlg95 as A,struct
from dnfw.image import bootstream as bs
SHA='06f891adbdb3bdb1698d04fe16d0a645c076d05521fce7cbd70f847ab536aa4a'
def verify_delta(build):
 assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==BASE_SHA
 assert sha256(build.read_bytes()).hexdigest()==SHA
 a,b=[load(p.read_bytes()).container for p in (BASE,build)]
 for n in (2,4,5,8):assert a.find(n)==b.find(n)
 x,y=[p.find(7).unpack() for p in (a,b)]
 assert y==(OUT/'op4.bin').read_bytes() and bs.walk(y).complete
 site=A.D.sw_to_load(A.SITE)
 assert bs.read_span(x,site,6)==A.ORIG
 def restore(p):
  v=bytearray(p)
  for start,obj in [(A.LOAD,A.body()),(site,A.jump(A.SW))]:
   assert bs.read_span(p,start,len(obj))==obj
   bs.write_span(v,start,bs.read_span(x,start,len(obj)))
  return bytes(v)
 assert bs.load_regions(x)==bs.load_regions(restore(y))
 assert not any(bs.read_span(y,A.STATE,0x140))
 cf=b.find(3).unpack()
 assert cf==(OUT/'cf.bin').read_bytes()
 def chunks(f):
  main,ch=platform.split(f.find(3).unpack())
  c=[platform.area.CodeChunk.unpack(v) for tag,v in ch if tag==platform.area.CODE]
  return main,{u.load:u.image for u in c},[(t,v) for t,v in ch if t!=platform.area.CODE]
 om,oc,ox=chunks(a)
 nm,nc,nx=chunks(b)
 assert ox==nx and oc.keys()==nc.keys()
 # All previous records keep their range, maker, destination, names and format.
 old,new=oc[0x46900000],nc[0x46900000]
 prev=bytearray(old[:348*60+8])
 for k in range(0,len(prev),4):
  ptr=struct.unpack_from('>I',prev,k)[0]
  if 0x46900000+348*60<=ptr<0x46900000+len(old):struct.pack_into('>I',prev,k,ptr+60)
 assert new[:len(prev)]==prev
 assert new[len(prev)+60:len(old)+60]==old[len(prev):]
 off=348*60
 assert struct.unpack_from('>5I',new,off+8)==(1,64,0,32512,0)
 assert nm[0xdc7f0-1024:0xdc7f0-1018]==om[0xdc7f0-1024:0xdc7f0-1018]
 assert nm[0x1f7d9c-1024:0x1f7d9c-992]==struct.pack('>8I',246,247,248,249,250,251,0,252)
 assert nm[0xcaace-1024:0xcaace-1014]==bytes.fromhex("203c0000015d2f4000a4")
 print('HW95 PASS. All 348 old records preserved. SHARC load map identical except WaveTone mixer hook and ANLG code.')
if __name__=='__main__':verify_delta(CANDIDATE)
