"""HW85 is HW84 with only the synth peak shifts changed from -2 to -3."""
from pathlib import Path
import hashlib
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw.perc import program as P,guard as G

BASE=Path('../builds/HW84/DN2-HW84-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW85-candidate.syx')
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw85')
SHA='82eb859e5331845c041afdd050e3d1e09a433a7d9dc958e0bd9f6968ce8c3b5e'
def verify_delta(build):
 assert __debug__
 old=BASE.read_bytes();data=build.read_bytes()
 assert hashlib.sha256(old).hexdigest()=='072950c55d3178ea18fc9af9af7a126e5801c4d0134ce5a5f43698bc4aff7d8a'
 a,b=[load(img).container for img in [old,data]]
 for n in (2,3,4,5,8):assert a.find(n)==b.find(n),n
 for n in ('hw41/meter.bin','hw41/lpg.bin','hw41/env.json','hw41/symbols.json'):
  assert (OUT/n).read_bytes()==(PRE/Path(n).name).read_bytes()
 for n in ('op4_dsp.py','fast81.py','hw21_weights.py','op4_image.py'):
  assert Path('scripts',n).read_bytes()==(PRE/n).read_bytes()
 assert Path('src/dnfw/perc/costs.py').read_bytes()==(PRE/'costs.py').read_bytes()
 assert (G.PERC_IDLE_FLOOR,G.CHANGE_COST,G.RESET_COST,G.FORGIVE,P.STEAL_STRIKES,P.MNM_BUDGET)==(12000,4000,36000,64,3,1000000)
 asm=(PRE/'op4.asm').read_text()
 needle="R13 = LSHIFT R10 BY -2;"
 assert asm.count(needle)==3 and asm.replace(needle,needle.replace('-2;','-3;'))==(OUT/'op4.asm').read_text()
 assert hashlib.sha256(data).hexdigest()==SHA
 code=bytearray((PRE/'op4-code.bin').read_bytes())
 before=bytearray(a.find(7).unpack())
 assert before==(PRE/'op4.bin').read_bytes()
 assert bs.read_span(before,D.PERC_L2_LOAD,len(code))==code
 assert code[8176:8182]==bytes.fromhex('0078a9fe9ac0')
 for off in (8350,8590,64446):
  assert code[off:off+6]==bytes.fromhex('0078dafeadc0')
  code[off+3]=0xfd
  bs.write_span(before,D.PERC_L2_LOAD+off,bytes(code[off:off+4]))
 assert code==(OUT/'op4-code.bin').read_bytes()
 assert before==b.find(7).unpack()==(OUT/'op4.bin').read_bytes()
 print('Only three DSP peak shift bytes changed (-2 -> -3). ColdFire, 320000, previous cost, P/8 and tables match HW84. PASS')
 print('HW85',hashlib.sha256(data).hexdigest())
def check_selector():
 import json,types
 from hw21_weights import weights
 cf=types.ModuleType('cf84')
 exec(Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW85'),cf.__dict__)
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
