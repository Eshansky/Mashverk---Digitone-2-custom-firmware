"""HW87 is HW86 with a cold guard ceiling and 352000 kit limit."""
from pathlib import Path
import hashlib
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw.perc import program as P,guard as G

BASE=Path('../builds/HW86/DN2-HW86-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW87-candidate.syx')
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw87')
SHA='0186ce5bbdb3b812dd25274cf8fd676ed15ad2b9aff62b2cf50151bdb1ee9b16'
def verify_delta(build):
 assert __debug__
 old=BASE.read_bytes();data=build.read_bytes()
 assert hashlib.sha256(old).hexdigest()=='a9fe302e618667cf149117f5d56dd828557c46681188d318c33ae1db887b51c6'
 a,b=[load(img).container for img in [old,data]]
 for n in (2,4,5,8):assert a.find(n)==b.find(n),n
 cf=a.find(3).unpack()
 old_cmp=bytes.fromhex('0c800004e2006394')
 assert cf.count(old_cmp)==1
 assert cf.replace(old_cmp,bytes.fromhex('0c8000055f006394'))==b.find(3).unpack()
 for n in ('hw41/meter.bin','hw41/lpg.bin','hw41/env.json','hw41/symbols.json'):
  assert (OUT/n).read_bytes()==(PRE/Path(n).name).read_bytes()
 for n in ('op4_dsp.py','fast81.py','hw21_weights.py','op4_image.py'):
  assert Path('scripts',n).read_bytes()==(PRE/n).read_bytes()
 assert Path('src/dnfw/perc/costs.py').read_bytes()==(PRE/'costs.py').read_bytes()
 assert (G.PERC_IDLE_FLOOR,G.CHANGE_COST,G.RESET_COST,G.FORGIVE,P.STEAL_STRIKES,P.MNM_BUDGET)==(12000,4000,36000,64,3,1000000)
 asm=(PRE/'op4.asm').read_text()
 import re,struct
 def normalize(t):
  return [re.sub(r'0xbe[0-9a-f]{4}|_[0-9]+[.]','XYZ',line.split('//')[0].strip()) for line in t.splitlines()]
 oldasm=normalize(asm)
 newasm=normalize((OUT/'op4.asm').read_text())
 at=oldasm.index('R11 = DM(0x2de024);')+1
 oldasm[at:at]=['R11 = PASS R11;','IF EQ JUMP XYZ;']
 at=oldasm.index('R11 = TRUNC F11;')+2
 oldasm[at:at]=['R8 = PASS R8;', 'IF NE JUMP XYZ;', 'R11 = 0x4c2c0;', 'R10 = R10 - R11;',
                 'R11 = 0x46500;', 'R10 = MIN(R10, R11);','.GLOBAL wr_pk_tmeasuredXYZ;', 'wr_pk_tmeasuredXYZ:']
 oldasm[oldasm.index('R8 = 0x61a80;')]='R8 = 0x46500;'
 assert oldasm==newasm
 assert (G.SYNTH_COLD_LIMIT,G.SYNTH_COLD_ALLOWANCE)==(288000,312000)
 assert hashlib.sha256(data).hexdigest()==SHA
 code=(OUT/'op4-code.bin').read_bytes()
 previous=(PRE/'op4-code.bin').read_bytes()
 assert len(code)==len(previous)+34
 assert code[2*0xf09:2*0xf13]==bytes.fromhex('00008d01dcab0c0fcc3dcdccbccf8c01b0dbabc1')
 assert code[8224:8230]==bytes.fromhex('0078a9fe9ac0')
 for off in (8398,8638,64494):
  assert code[off:off+6]==bytes.fromhex('0078dafdadc0')
 before=a.find(7).unpack()
 after=b.find(7).unpack()
 assert before==(PRE/'op4.bin').read_bytes() and after==(OUT/'op4.bin').read_bytes()
 n=len(D.objects()['perc'])
 assert bs.read_span(before,D.PERC_L2_LOAD,n)==previous+bytes(34)+bs.read_span(after,D.PERC_L2_LOAD,n)[len(code):]
 assert bs.read_span(after,D.PERC_L2_LOAD,len(code))==code
 def f(x):return struct.unpack('<f',struct.pack('<f',x))[0]
 tenth=f(.1)
 for period in range(G.PERIOD_MIN,G.PERIOD_MAX+1):
  assert int(f(period*tenth))==int(period*tenth)==period//10
 print('P/10 verified over 600000..733000. DSP +34 bytes. Only kit constant in ColdFire changed, 320000 -> 352000. Previous x1.25, peak x1.125 and weights match HW86. PASS')
 print('HW87',hashlib.sha256(data).hexdigest())
def check_selector():
 import json,types
 from hw21_weights import weights
 cf=types.ModuleType('cf87')
 exec(Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW87'),cf.__dict__)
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
   assert allowed(i,t)==int((i+1)*weights.get(t,0)<=352000)
 for total,ids in [(352000,[14,12,11,9]+[7]*3+[6]*9),(352003,[14,9,8]+[7]*7+[6]*6)]:
  assert sum(weights[t] for t in ids)==total
  fill(ids[:-1])
  assert allowed(len(ids)-1,ids[-1])==int(total<=352000)
  assert cf.rd(sy['gr_total'])==total
 fill([7]*16)
 assert cf.call(sy['gr_kit_total'])==351792 and not allowed(15,6)
 fill([6]*13)
 assert not allowed(13,6) and cf.call(sy['gr_kit_total'])==349440
 fill([6]*16)
 assert allowed(0,7) and allowed(0,6) and allowed(0,4)
 print('240 selector decisions, 352000 allowed, 352003 refused, 16 WAVE, 13 OP4, lighter replacements PASS')
 # Exercise all mixtures on real selector code, without patching emulator memory.
 import csv
 combos=[]
 for op in range(17):
  for wave in range(17-op):
   if not op+wave:continue
   kit=[6]*op+[7]*wave
   cost=sum(weights[t] for t in kit)
   fill(kit[:-1])
   accept=allowed(len(kit)-1,kit[-1])
   assert cf.rd(sy['gr_total'])==cost and accept==int(cost<=352000)
   combos.append([op,wave,cost,accept])
 assert len(combos)==152
 with Path('../benchmarks/guard87/selector.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f)
  w.writerow(['OP4','WAVE','cost','allowed'])
  w.writerows(combos)
 print('152 OP-4 and WAVE combinations PASS')
if __name__=='__main__':
 verify_delta(CANDIDATE)
 check_selector()
