"""HW96 uses the complete HW95a CPU image. Replace only section 7 with the tested ANLG DSP."""
from pathlib import Path
from hashlib import sha256
from dnfw.firmware.load import load
from dnfw.osport.port import assemble
from dnfw import safety
from build94 import STOCK
from verify95a import SHA as VERIFIED,verify_delta as verify_base
from anlg96 import OUT as MODEL,align_image

BASE=Path('../builds/HW95a/DN2-HW95a-OS1.11.syx')
OUT=MODEL.parent/'hw96'
TEST=MODEL.parent/'hw96-verified'
NAME='DN2-HW96-OS1.11.syx'
CANDIDATE=TEST/'stage'/NAME
DEST=Path('../builds/HW96')
DSP_SHA='4b50bd3974e505a6902746b3ea19b948ca96f1d800a68d552e16e56c69dcdde4'
def verify_delta(p):
 assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==VERIFIED
 raw=p.read_bytes()
 ok,msg=safety.report(safety.preflight(load(STOCK.read_bytes()),raw))
 print(msg,flush=True)
 assert ok and safety.VERSION=='1.11'
 a,b=[load(d).container for d in (BASE.read_bytes(),raw)]
 for i in (2,3,4,5,8):
  assert a.find(i)==b.find(i),i
 assert b.find(3).unpack()==(OUT/'cf.bin').read_bytes()
 dsp=b.find(7).unpack()
 model=(MODEL/'op4.bin').read_bytes()
 assert sha256(model).hexdigest()==DSP_SHA
 assert dsp==align_image(model)==(OUT/'op4.bin').read_bytes()
 assert a.find(7)!=b.find(7)
 print('ColdFire, bootstrap, updater, metadata and Outbox identical to HW95a. ANLG payload matches test, aligned DSP SHA256',sha256(dsp).hexdigest())
 print(p,len(raw),sha256(raw).hexdigest())
def build():
 verify_base(BASE)
 cf=load(BASE.read_bytes()).container.find(3).unpack()
 assert cf==(MODEL.parent/'hw95a/cf.bin').read_bytes()
 dsp=(MODEL/'op4.bin').read_bytes()
 assert sha256(dsp).hexdigest()==DSP_SHA
 dsp=align_image(dsp)
 for f in ['hw41/env.json','hw41/symbols.json','hw41/lpg.bin','hw41/meter.bin','op4-code.bin','cf.bin']:
  dest=OUT/f
  dest.parent.mkdir(exist_ok=True,parents=True)
  dest.write_bytes((MODEL.parent/'hw95a'/f).read_bytes())
 (OUT/'op4.bin').write_bytes(dsp)
 data=assemble(STOCK.read_bytes(),cf,dsp)
 CANDIDATE.parent.mkdir(parents=True,exist_ok=True)
 CANDIDATE.write_bytes(data)
 verify_delta(CANDIDATE)
 (CANDIDATE.parent/'SHA256SUMS').write_text(sha256(data).hexdigest()+'  '+NAME+'\n')
if __name__=='__main__':build()
