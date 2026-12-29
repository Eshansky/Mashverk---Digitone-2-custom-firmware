"""Re-link the FX frame call. Retain the verified DSP and all other bytes."""
from build95 import STOCK,BASE,BASE_SHA,load,sha256,assemble,Path
import json,struct
from dnfw.mods import platform
from verify95 import SHA as PRE_SHA
PRE=Path('../builds/HW95/DN2-HW95-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW95a-candidate.syx')
OUT=Path('../benchmarks/op4/hw95a')
DEST=Path('../builds/HW95a')
def validate_delta(data):
 assert __debug__ and sha256(PRE.read_bytes()).hexdigest()==PRE_SHA
 a,b=[load(v).container for v in (PRE.read_bytes(),data)]
 for i in (2,4,5,7,8):assert a.find(i)==b.find(i)
 old,new=[c.find(3).unpack() for c in (a,b)]
 assert new==(OUT/'cf.bin').read_bytes() and len(new)==len(old)
 diffs=[i for i,(l,r) in enumerate(zip(old,new)) if l!=r]
 assert len(diffs)==1,diffs[:8]
 p=diffs[0]
 assert old[p-5:p+1]==bytes.fromhex('4eb946801e5c')
 assert new[p-5:p+1]==bytes.fromhex('4eb946801e6c')
 main,ch=platform.split(new)
 mods={c.load:c.image for tag,v in ch if tag==platform.area.CODE for c in [platform.area.CodeChunk.unpack(v)]}
 def fetch(addr,n):
  start=next(k for k in mods if k<=addr<k+len(mods[k]))
  return mods[start][addr-start:addr-start+n]
 at=0x275ca-1024
 assert main[at:at+6]==bytes.fromhex('4ef94670f2c6')
 actual=struct.unpack('>I',fetch(0x4670f2d2,4))[0]
 assert actual==json.loads((OUT/'hw41/env.json').read_text())['transport77']==0x46801e6c
 assert fetch(actual,10)==bytes.fromhex('32398000686a4fefffd4')
 print('One byte changed in ColdFire image, frame calls linked transport77, all other sections including DSP identical. PASS')
def build():
 assert sha256(BASE.read_bytes()).hexdigest()==BASE_SHA
 dsp=load(PRE.read_bytes()).container.find(7).unpack()
 assert dsp==(OUT.parent/'hw95/op4.bin').read_bytes()
 for file in ['op4.bin','op4-code.bin','hw41/meter.bin','hw41/lpg.bin','anlg.asm']:
  (OUT/file).write_bytes((OUT.parent/'hw95'/file).read_bytes())
 data=assemble(STOCK.read_bytes(),(OUT/'cf.bin').read_bytes(),dsp)
 validate_delta(data)
 CANDIDATE.write_bytes(data)
 print(CANDIDATE,len(data),sha256(data).hexdigest())
if __name__=='__main__':build()
