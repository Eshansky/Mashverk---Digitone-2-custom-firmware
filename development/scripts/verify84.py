"""HW84 is HW83 with only the synth last-cost shift changed from -1 to -2."""
from pathlib import Path
import hashlib
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw.perc import program as P,guard as G

BASE=Path('../builds/HW83/DN2-HW83-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW84-candidate.syx')
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw84')
SHA='072950c55d3178ea18fc9af9af7a126e5801c4d0134ce5a5f43698bc4aff7d8a'
def verify_delta(build):
 assert __debug__
 old=BASE.read_bytes();data=build.read_bytes()
 assert hashlib.sha256(old).hexdigest()=='28eea8b36c4fe322d13cc8b58692fa66a216333c414652d67a6ca52790ad08a5'
 a,b=[load(img).container for img in [old,data]]
 for n in (2,3,4,5,8):assert a.find(n)==b.find(n),n
 for n in ('hw41/meter.bin','hw41/lpg.bin','hw41/env.json','hw41/symbols.json'):
  assert (OUT/n).read_bytes()==(PRE/Path(n).name).read_bytes()
 for n in ('op4_dsp.py','fast81.py','hw21_weights.py','op4_image.py'):
  assert Path('scripts',n).read_bytes()==(PRE/n).read_bytes()
 assert Path('src/dnfw/perc/costs.py').read_bytes()==(PRE/'costs.py').read_bytes()
 assert (G.PERC_IDLE_FLOOR,G.CHANGE_COST,G.RESET_COST,G.FORGIVE,P.STEAL_STRIKES,P.MNM_BUDGET)==(12000,4000,36000,64,3,1000000)
 asm=(PRE/'op4.asm').read_text()
 needle="this slot's last cost\n      R10 = LSHIFT R9 BY -1;\n      R9 = R9 + R10;"
 assert asm.count(needle)==1 and asm.replace(needle,needle.replace('-1;','-2;'))==(OUT/'op4.asm').read_text()
 code=bytearray((PRE/'op4-code.bin').read_bytes())
 before=bytearray(a.find(7).unpack())
 assert before==(PRE/'op4.bin').read_bytes()
 assert bs.read_span(before,D.PERC_L2_LOAD,len(code))==code
 assert code[8176:8182]==bytes.fromhex('0078a9ff9ac0')
 code[8179]=0xfe
 assert code==(OUT/'op4-code.bin').read_bytes()
 bs.write_span(before,D.PERC_L2_LOAD+8176,bytes(code[8176:8180]))
 assert before==b.find(7).unpack()==(OUT/'op4.bin').read_bytes()
 print('Only DSP byte +8179 in synth code changed: LSHIFT -1 -> -2. ColdFire, 320000, peak, P/8 and tables are identical to HW83. PASS')
 print('HW84',hashlib.sha256(data).hexdigest())
def check_selector():
 import json,types
 from hw21_weights import weights
 cf=types.ModuleType('cf84')
 exec(Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW84'),cf.__dict__)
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
