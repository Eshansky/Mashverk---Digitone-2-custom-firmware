"""Reassemble and patch only the BUS BASE helper. Leave sends, voice filters and mixer untouched."""
from chain145 import *
import chain145,hashlib
from dnfw.image import bootstream as bs
parent=p.parent/'mashverk148'
before=(parent/'final7.bin').read_bytes()
assert hashlib.sha256(before).hexdigest()=='ba12e70f19d95b6765465a9ce7f693aefa6d888c082bb28f07410d12ba764783'
old=loc.assemble((parent/'shape145.src').read_text(),sw(FX))[1]
new=chain145.helpers()
print('old/new helper sizes',len(old),len(new))
assert bs.read_span(before,FX,len(old))==old
off=2*(0xbc969b-sw(FX))
assert len(old)==len(new) and old[:off]==new[:off] and old[off+14:]==new[off+14:]
print('changed sequence',old[off:off+14].hex(),new[off:off+14].hex())
assert old[off+8:off+14].hex()=='3e02200088ff'
assert new[off:off+6].hex()=='3e02007888ff'
new+=bytes(12*6)
new+=bytes(-len(new)%32)
assert FX+len(new)<SEND
pieces=bytearray()
for h in bs.walk(before).blocks:
 if h.target==FX:
  assert h.count==1152 and h.target%32==0
  pieces+=bs.block(FX,new)
 else:
  assert h.target>=FX+len(new) or h.target+h.count<=FX
  pieces+=before[h.offset:h.end]
out=D._finish(pieces)
assert len(out)<1048576
assert bs.read_span(out,FX,len(new))==new
for a,h in zip(bs.walk(before).blocks,bs.walk(out).blocks,strict=True):
 assert a.target==h.target
 if a.target!=FX: assert before[a.offset:a.end]==out[h.offset:h.end],hex(a.target)
(p/'final7.bin').write_bytes(out)
print('BUS auxiliary code only, trailing prefetch padding. DSP size',len(out),'sha256',hashlib.sha256(out).hexdigest())
