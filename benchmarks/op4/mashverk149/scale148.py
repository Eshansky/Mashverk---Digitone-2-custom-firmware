"""Regenerate exactly the existing three accumulators, with native send trim."""
from chain145 import *
from dnfw.image import bootstream as bs
import chain145, hashlib
prev=(p.parent/'mashverk147/final7.bin').read_bytes()
assert hashlib.sha256(prev).hexdigest()=='50d64b8e266339d21f7992052d070146bd322f1fba1e900de8b5045107102cf1'
old=chain145.push(0)
new=chain145.push()
assert len(old)==len(new)<1024 and bs.read_span(prev,SEND,len(old))==old
raw=bytearray(prev)
bs.write_span(raw,SEND,new)
out=D._finish(raw)
print('send',hex(SEND),len(new),sum(a!=b for a,b in zip(old,new)),'bytes differ')
assert bs.read_span(out,SEND,len(new))==new and len(out)==len(prev)
assert [(v.target,v.count) for v in bs.walk(prev).blocks]==[(v.target,v.count) for v in bs.walk(out).blocks]
for a,h in zip(bs.walk(prev).blocks,bs.walk(out).blocks):
 if a.target!=SEND:assert prev[a.offset:a.end]==out[h.offset:h.end],hex(a.target)
(p/'final7.bin').write_bytes(out)
print('Only the BUS send block changed. DSP',len(out),hashlib.sha256(out).hexdigest())
