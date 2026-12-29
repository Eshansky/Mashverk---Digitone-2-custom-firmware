"""HW86 is HW85 with only the synth dynamic reserve changed from 1/8 to 1/10."""
from pathlib import Path
import hashlib
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw.perc import program as P,guard as G

BASE=Path('../builds/HW85/DN2-HW85-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW86-candidate.syx')
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw86')
SHA='a9fe302e618667cf149117f5d56dd828557c46681188d318c33ae1db887b51c6'
def verify_delta(build):
 assert __debug__
 old=BASE.read_bytes();data=build.read_bytes()
 assert hashlib.sha256(old).hexdigest()=='82eb859e5331845c041afdd050e3d1e09a433a7d9dc958e0bd9f6968ce8c3b5e'
 a,b=[load(img).container for img in [old,data]]
 for n in (2,3,4,5,8):assert a.find(n)==b.find(n),n
 for n in ('hw41/meter.bin','hw41/lpg.bin','hw41/env.json','hw41/symbols.json'):
  assert (OUT/n).read_bytes()==(PRE/Path(n).name).read_bytes()
 for n in ('op4_dsp.py','fast81.py','hw21_weights.py','op4_image.py'):
  assert Path('scripts',n).read_bytes()==(PRE/n).read_bytes()
 assert Path('src/dnfw/perc/costs.py').read_bytes()==(PRE/'costs.py').read_bytes()
 assert (G.PERC_IDLE_FLOOR,G.CHANGE_COST,G.RESET_COST,G.FORGIVE,P.STEAL_STRIKES,P.MNM_BUDGET)==(12000,4000,36000,64,3,1000000)
 asm=(PRE/'op4.asm').read_text()
 import re,struct
 def normalize(t):
  return [re.sub(r'0xbe[0-9a-f]{4}', 'pc',line).split('//')[0].strip() for line in t.splitlines()]
 oldasm=normalize(asm)
 newasm=normalize((OUT/'op4.asm').read_text())
 at=oldasm.index('R10 = R13 - R8;')+1
 assert oldasm[at:at+2]==['R11 = LSHIFT R13 BY -3;', 'R10 = R10 - R11;']
 assert oldasm[:at]+['R12 = 0x0;', 'F11 = FLOAT R13 BY R12;', 'R12 = 0x3dcccccd;', 'F11 = F11 * F12;', 'R11 = TRUNC F11;']+oldasm[at+1:]==newasm
 assert hashlib.sha256(data).hexdigest()==SHA
 code=(OUT/'op4-code.bin').read_bytes()
 previous=(PRE/'op4-code.bin').read_bytes()
 assert len(code)==len(previous)+14
 assert code[2*0xf05:2*0xf0f]==bytes.fromhex('00008d01dcab0c0fcc3dcdccbccf8c01b0dbabc1')
 assert code[8190:8196]==bytes.fromhex('0078a9fe9ac0')
 for off in (8364,8604,64460):
  assert code[off:off+6]==bytes.fromhex('0078dafdadc0')
 before=a.find(7).unpack()
 after=b.find(7).unpack()
 assert before==(PRE/'op4.bin').read_bytes() and after==(OUT/'op4.bin').read_bytes()
 n=len(D.objects()['perc'])
 assert bs.read_span(before,D.PERC_L2_LOAD,n)==previous+bytes(14)+bs.read_span(after,D.PERC_L2_LOAD,n)[len(code):]
 assert bs.read_span(after,D.PERC_L2_LOAD,len(code))==code
 def f(x):return struct.unpack('<f',struct.pack('<f',x))[0]
 tenth=f(.1)
 for period in range(G.PERIOD_MIN,G.PERIOD_MAX+1):
  assert int(f(period*tenth))==int(period*tenth)==period//10
 print('P/10 verified over 600000..733000. DSP +14 bytes. Previous cost x1.25, peak x1.125, ColdFire and weights match HW85. PASS')
 print('HW86',hashlib.sha256(data).hexdigest())
def check_selector():
 import json,types
 from hw21_weights import weights
 cf=types.ModuleType('cf84')
 exec(Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW86'),cf.__dict__)
 assert cf.fw.container.find(3)==load(CANDIDATE.read_bytes()).container.find(3)
 sy=json.loads((OUT/'hw41/symbols.json').read_text())
 assert [cf.rd(sy['gr_weight']+i*4) for i in range(15)]==[weights.get(i,0) for i in range(15)]
 def fill(ids):
  for i,t in enumerate(ids+[4]*(16-len(ids))):
   cf.u.mem_write(cf.kit+52+1163*i+222,bytes([t]))
  assert cf.call(sy['gr_kit_total'])==sum(weights.get(t,0) for t in ids)
 def allowed(i,t):
  return cf.call(sy['gr_allowed'],i,t)
 for t in range(15):
  for i in range(16):
   fill([t]*i)
   assert allowed(i,t)==int((i+1)*weights.get(t,0)<=320000)
 for total,ids in [(319999,[6]*3+[7]*2+[8,11,13,5]+[6]*6),(320003,[6]*4+[9]*2+[11,12]+[5]*2+[6]*5+[9])]:
  assert sum(weights[t] for t in ids)==total
  fill(ids[:-1])
  assert allowed(len(ids)-1,ids[-1])==int(total<=320000)
 fill([7]*14)
 assert not allowed(14,7) and allowed(14,13) and not allowed(14,14)
 print('240 selector decisions, 319999 allowed, 320003 refused, 14 WAVE tracks PASS')
if __name__=='__main__':
 verify_delta(CANDIDATE)
 check_selector()
