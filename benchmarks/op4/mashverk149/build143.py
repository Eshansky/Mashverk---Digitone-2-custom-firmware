"""Keep the verified HW142 ColdFire image, allocator and both guard tables intact."""
from synth143 import *
from dnfw.firmware.load import load
from dnfw.osport.port import assemble
from dnfw import safety
from build94 import STOCK
import sys
sha=lambda body:hashlib.sha256(body).hexdigest()
prior=p.parents[2]/'builds/HW142/DN2-HW142-OS1.11.syx'
assert sha(prior.read_bytes())=='de4efd7e91e2823a8c478d05c7f15a2fd70d380c4ad65e0348e469f1d141e0e9'
orig=load(prior.read_bytes()).container
data=orig.find(7).unpack()
assert data==(p.parent/'wt142/final7.bin').read_bytes()
assert orig.find(3).unpack()==(p.parent/'wt142/cf.bin').read_bytes()
def pad(a):return a+bytes(-len(a)%32)
def optimized():
 loc.p=p
 chunks={STRING:pad(engine(False)),LOGIC:pad(engine(True))}
 assert not (RING & 2047)
 assert bs.read_span(data,wv.BANK,len(wv.bank))==wv.bank
 w=D.dm_to_load(0x2e1084)
 lut=D.dm_to_load(LUT)
 tab=tables()
 stop=D.dm_to_load(0x2e3400)
 assert w<lut<lut+len(tab)<stop
 assert max(SCR+11*4,TMP+128)<=0x2e5380 and SCR+11*4<=0x2e52d0
 assert len(chunks[STRING])<=8192 and len(chunks[LOGIC])<=4064
 assert bs.read_span(data,w,stop-w)==bytes(stop-w)
 out=bytearray();seen=[]
 for h in bs.walk(data).blocks:
  a=h.target
  if a in chunks:
   assert not h.flags and not h.argument
   print('program',hex(a),h.count,'->',len(chunks[a]))
   out+=bs.block(a,chunks[a]);seen.append(a)
  elif a==w:
   assert h.count==stop-w and h.flags==bs.FLAG_FILL and not h.argument
   out+=bs.block(w,flags=bs.FLAG_FILL,count=lut-w)
   out+=bs.block(lut,tab)
   out+=bs.block(lut+len(tab),flags=bs.FLAG_FILL,count=stop-lut-len(tab))
   print('L1',hex(LUT),len(tab));seen.append(w)
  else:out+=data[h.offset:h.end]
 assert sorted(seen)==sorted([*chunks,w])
 img=D._finish(out)
 assert bs.walk(img).entry_point==bs.walk(data).entry_point
 def same(d):
  return [d[h.offset:h.end] for h in bs.walk(d).blocks if h.target not in chunks and not w<=h.target<stop]
 assert same(img)==same(data)
 for a,q in {**chunks,lut:tab}.items():
  assert bs.read_span(img,a,len(q))==q
  assert all(h.target==a or h.target+h.count<=a or h.target>=a+len(q) for h in bs.walk(img).blocks)
 assert bs.read_span(img,w,stop-w)==bytes(lut-w)+tab+bytes(stop-lut-len(tab))
 from fxpatch143 import apply
 img=apply(img)
 assert len(img)<1048576
 (p/'final7.bin').write_bytes(img)
 print('DSP',len(img),sha(img),'all unrelated blocks identical')
 return img
def pack(d):
 syx=assemble(STOCK.read_bytes(),(p/'cf.bin').read_bytes(),d)
 fw=load(syx).container
 assert fw.find(7).unpack()==d
 assert fw.find(3).unpack()==(p/'cf.bin').read_bytes()
 for k in (2,4,5,8):assert orig.find(k)==fw.find(k)
 ok,desc=safety.report(safety.preflight(load(STOCK.read_bytes()),syx));print(desc);assert ok
 out=p/'stage';out.mkdir(exist_ok=True)
 f=out/'DN2-HW143-OS1.11.syx';f.write_bytes(syx)
 (out/'SHA256SUMS').write_text(sha(syx)+'  '+f.name+'\n')
 print(f.name,len(syx),sha(syx))
if __name__=='__main__':
 if 'pack' in sys.argv:
  d=(p/'final7.bin').read_bytes()
  assert optimized()==d
  pack(d)
 else:optimized()
