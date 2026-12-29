from candidate129 import p,syx,load
from dnfw.mods import platform
import json,hashlib
prev=p.parents[2]/'builds/HW134/DN2-HW134-OS1.11.syx'
def split(file):
 b=load(file.read_bytes()).container
 return b,platform.split(b.find(3).unpack())
v1,(a,c)=split(prev);v2,(b,d)=split(syx)
print(syx.name,hashlib.sha256(syx.read_bytes()).hexdigest())
for i in (2,4,5,8):
 assert v1.find(i)==v2.find(i)
 print('section',i,'identical')
assert len(c)==len(d)==9 and len(a)==len(b)
marks=[]
for a1,root,parts in [(a,p.parent/'wt134out',c),(b,p,d)]:
 sy=json.loads((root/'symbols.json').read_text())
 chunk=platform.area.CodeChunk.unpack(parts[-1][1])
 assert chunk.load==0x46860000 and chunk.image==(root/'twin.bin').read_bytes()
 assert chunk.load+len(chunk.image)+chunk.bss==0x468eb000
 for site,name in [(0x4012095c,'twin_entry'),(0x4002e466,'twin_poll')]:
  ix=site-platform.BASE
  assert int.from_bytes(a1[ix:ix+4],'big')==sy[name]
  marks+=list(range(ix,ix+4))
# Paired ColdFire build. The loader points to the relocated UI poll routine.
def strip(root):
 addr=json.loads((root/'cf/hw41/symbols.json').read_text())['wr_poll']
 fw=(root/'twin.bin').read_bytes()
 tag=addr.to_bytes(4,'big')
 assert fw.count(tag)==1
 return fw.replace(tag,bytes(4))
assert strip(p)==strip(p.parent/'wt134out')
assert (p/'symbols').read_bytes()==(p.parent/'wt134out/symbols').read_bytes()
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from settings135 import *
from dnfw.perc import costs
import struct
from kernel import ft,lo
a1=v1.find(7).unpack();a2=v2.find(7).unpack()
# Existing blocks other than the oscillator must remain byte-exact, apart from
# the 17 dispatch checks, the single mixer hook and three tables.
ok=set(range(D.sw_to_load(0x1c1f9c),D.sw_to_load(0x1c1f9c)+6))
for start in (D.dm_to_load(D.LOOKUP16_DM),D.dm_to_load(ft.COST),D.WORST_DDR+costs.MNM_BASE*4):
 for t in peak135:ok.update(range(start+t*4,start+t*4+4))
orig=bs.read_span(a1,lo,0x11220)
ok.update(lo+j+2 for j in range(len(orig)-5) if orig[j:j+6]==bytes.fromhex('8c0f12002cc3'))
def data(image):
 return [(h.target,h.count,h.flags,bytes(image[h.end-h.count:h.end]) if not h.flags&bs.FLAG_FILL else b'') for h in bs.walk(image).blocks if h.target not in [0x200e7c00,BUS,SIDE,MAP]]
for a,b in zip(data(a1),data(a2),strict=True):
 assert a[:3]==b[:3]
 if a[3]!=b[3]:
  diff=[a[0]+i for i,(x,y) in enumerate(zip(a[3],b[3])) if x!=y]
  print(hex(a[0]),len(diff),'changed bytes',list(map(hex,diff[:8])))
  assert all(z in ok for z in diff),[hex(z)for z in diff if z not in ok][:5]
print('PASS loader binary identical to HW134 after resolving wr_poll, SHARC changes scoped')
