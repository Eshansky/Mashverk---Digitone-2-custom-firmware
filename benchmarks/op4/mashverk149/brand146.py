"""Mashverk 1.0.3. Native 128x64 rotating startup mark."""
from mashmark import ink as frame, N as FRAME_COUNT
import struct
def wordframe(f,boot):
 return boot.image_from_pixels({(x,63-y) for x,y in frame(f)})
def install(patch,parts):
 from dnfw.mods import bootscreen as b,platform
 from dnfw import bootanim
 spec=b.SPEC
 site=spec['intro_va']-b.BASE
 assert patch[site:site+8].hex()==spec['intro_stock']
 assert not any(k in (b'ANIZ',b'BOOT',b'ANIM') for k,_ in parts)
 ims=[wordframe(f,b) for f in range(FRAME_COUNT)]
 tim=bytes(i%FRAME_COUNT for i in range(175))
 data=struct.pack('>II',len(ims),len(tim))+tim+bytes((-len(tim))%4)
 prev=bytes(1024)
 for im in ims:
  data+=bootanim.delta(prev,im);prev=im
 assert bootanim.decode(data)==ims
 patch[site:site+8]=struct.pack('>HIH',0x4ef9,spec['stamp'],0x4e71)
 lo=spec['load'];hi=lo+len(bytes.fromhex(spec['code']))
 assert hi<0x4670c000
 for t,v in parts:
  c=platform.area.CodeChunk.unpack(v)
  assert hi<=c.load or lo>=c.load+len(c.image)+c.bss
 parts.append((b'ANIZ',data))
 parts.append((platform.area.CODE,platform.area.CodeChunk(spec['load'],bytes.fromhex(spec['code'])).pack()))
 print('Mashverk 1.0.3',len(data),'bytes',len(ims),'delta frames')
