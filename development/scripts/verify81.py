"""Verify HW81 control admission and DSP weights against HW80."""
import hashlib, json, re
from collections import Counter
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.perc import program as P
from op4_native import assemble
from op4_dsp import SLOT_COSTS
import op4_image
from hw21_weights import weights
assert __debug__
out=Path('../benchmarks/op4')
before=Path('../backups/pre-hw81')
oldfile=Path('../builds/HW80/DN2-HW80-OS1.11.syx')
newfile=Path('../builds/OP4-HW81-candidate.syx')
hashes=[hashlib.sha256(f.read_bytes()).hexdigest() for f in (oldfile,newfile)]
assert hashes[0]=='54827a73254a24fc828569b482392e64bc826e3a5eaee08d4fc306b683f9e659'
print(*hashes,flush=True)
a,b=[load(f.read_bytes()).container for f in (oldfile,newfile)]
for k in (2,4,5,8):assert a.find(k)==b.find(k)
assert a.find(7).unpack()==(before/'op4.bin').read_bytes()
assert b.find(7).unpack()==(out/'op4.bin').read_bytes()
for path in ('src/dnfw/perc/guard.py','src/dnfw/perc/costs.py','scripts/hw21_weights.py'):
 assert Path(path).read_bytes()==(before/Path(path).name).read_bytes()
def weights_source(s):return s.read_text().split('SLOT_PEAKS = ')[1].split('def build')[0]
assert weights_source(before/'op4_dsp.py')==weights_source(Path('scripts/op4_dsp.py'))
op4_image.md_only()
assert P.MNM_BUDGET==1000000 and set(P.MNM_TYPES)==set(SLOT_COSTS)==set(weights)
assert min(SLOT_COSTS.values())>0 and max(SLOT_COSTS.values())*16<P.MNM_BUDGET
import fast81
fast81.check(b.find(7).unpack())
# Run both actual ColdFire selectors. Verify not just the table but the transition at 320k.
import types
for rev,path in [(80,oldfile),(81,newfile)]:
 cf=types.ModuleType(f'cf{rev}')
 source=Path('scripts/op4_coldfire.py').read_text()
 source,n=re.subn(r"fw=load\(Path\('[^']+'\).read_bytes\(\)\)",f"fw=load(Path('{path}').read_bytes())",source)
 assert n==1
 if rev==80:source=source.replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw81/env.json')
 exec(source,cf.__dict__)
 sy=json.loads((before/'symbols.json' if rev==80 else out/'hw41/symbols.json').read_text())
 assert [cf.rd(sy['gr_weight']+i*4) for i in range(15)]==[weights.get(i,0) for i in range(15)]
 for ty in range(15):
  for i in range(16):cf.u.mem_write(cf.kit+52+1163*i+222,bytes([4]))
  for n in range(1,17):
   price=weights.get(ty,0)
   assert cf.call(sy['gr_allowed'],n-1,ty)==int(n*price<=320000),(ty,n)
   cf.u.mem_write(cf.kit+52+1163*(n-1)+222,bytes([ty]))
   assert cf.call(sy['gr_kit_total'])==price*n
 for target,kit in [(319999,[7]*9+[14]*3+[12]*2),
                    (320000,[7]*7+[6,6,14,14,11,5,5,13]),
                    (320001,[7]*6+[6,6,9,9,9,12,11,5,10])]:
  assert sum(weights[k] for k in kit)==target
  for i,t in enumerate(kit[:-1]+[4]*(17-len(kit))):
   cf.u.mem_write(cf.kit+52+1163*i+222,bytes([t]))
  assert cf.call(sy['gr_kit_total'])==target-weights[kit[-1]]
  assert cf.call(sy['gr_allowed'],len(kit)-1,kit[-1])==int(target<=320000)
 print('HW',rev,'319999 / 320000 / 320001 accepted / accepted / denied PASS')
 print('HW',rev,'MACHINE SEL 240 totals and 240 admissions PASS',flush=True)
print('Static weights',SLOT_COSTS)
print('CPU Guard and GR_LIMIT 320000 unchanged PASS')
