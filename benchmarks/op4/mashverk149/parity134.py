from candidate129 import p,syx,load
from dnfw.mods import platform
import json,hashlib
prev=p.parents[2]/'builds/HW132/DN2-HW132-OS1.11.syx'
def split(file):
 b=load(file.read_bytes()).container
 return b,platform.split(b.find(3).unpack())
v1,(a,c)=split(prev);v2,(b,d)=split(syx)
print(syx.name,hashlib.sha256(syx.read_bytes()).hexdigest())
for i in (2,4,5,7,8):
 assert v1.find(i)==v2.find(i)
 print('section',i,'identical')
assert len(c)==len(d)==9 and len(a)==len(b)
marks=[]
for a1,root,parts in [(a,p.parent/'wt132',c),(b,p,d)]:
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
assert strip(p)==strip(p.parent/'wt133r')
assert (p/'symbols').read_bytes()==(p.parent/'wt133r/symbols').read_bytes()
assert (p/'final7.bin').read_bytes()==(p.parent/'wt132/final7.bin').read_bytes()
print('PASS loader binary identical to HW133 after resolving wr_poll, identical symbols. DSP identical to HW132.')
