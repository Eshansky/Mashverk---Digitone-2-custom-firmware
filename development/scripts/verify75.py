"""Verify HW75 by rebuilding both section 7 images from the HW74 assembly listing."""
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
before=Path('../backups/pre-hw75')
oldfile=Path('../builds/HW74/DN2-HW74-OS1.11.syx')
newfile=Path('../builds/OP4-HW75-candidate.syx')
hashes=[hashlib.sha256(f.read_bytes()).hexdigest() for f in (oldfile,newfile)]
assert hashes[0]=='b3cc1f05dc56729eb17e8eb1c938e862a63f7e334043498a54c5303c275d4918'
print(*hashes,flush=True)
a,b=[load(f.read_bytes()).container for f in (oldfile,newfile)]
for k in (2,3,4,5,8):assert a.find(k).unpack()==b.find(k).unpack(),k
print('ColdFire and all non-DSP sections identical PASS',flush=True)
for path in ('src/dnfw/perc/guard.py','src/dnfw/perc/costs.py','scripts/hw21_weights.py','scripts/op4_image.py'):
 assert Path(path).read_bytes()==(before/Path(path).name).read_bytes()
for name in ['meter.bin','lpg.bin']:
 assert (before/name).read_bytes()==(out/'hw41'/name).read_bytes()
legacy={5:12000,6:60000,7:34000,8:78000,9:70000,10:75000,11:12000,12:12000,13:12000,14:12000}
op4_image.md_only()
assert P.MNM_BUDGET==1000000
assert set(legacy)==set(SLOT_COSTS)==set(P.MNM_TYPES)==set(weights)
assert min(SLOT_COSTS.values())>0 and max(SLOT_COSTS.values())*16<P.MNM_BUDGET
assert P.CUSTOM_COSTS=={13:12000,14:12000}
assert all(SLOT_COSTS[k]<=legacy[k] for k in legacy)
print('Legacy ceiling 1000000. Worst static sum for any 16 slots',16*max(SLOT_COSTS.values()))
text=(before/'op4.asm').read_text()
old,ob,_=assemble(text)
assert old==text and ob==(before/'op4-code.bin').read_bytes()
hits=Counter()
def replace(match):
 ty=int(match[2],16)
 if ty not in legacy or int(match[3],16)!=legacy[ty]:return match[0]
 hits[ty]+=1
 return match[1]+hex(SLOT_COSTS[ty])+';'
pattern=r'(      R12 = (0x[\da-f]+);\n      COMP\(R2, R12\);\n      IF NE JUMP [^\n]+\n      R4 = )(0x[\da-f]+);(?=\n      R14 = 0x1;)'
expected=re.sub(pattern,replace,text)
assert hits=={t:16 for t in legacy},hits
new,nb,_=assemble(expected)
assert new==(out/'op4.asm').read_text() and nb==(out/'op4-code.bin').read_bytes()
print('Only 10 per-machine weight constants x 16 slots and assembler relocations PASS',len(ob),len(nb),flush=True)
import peq70,lpg_dsp,cz17_layout,chip_layout
from op4_dsp import bank,sine,tables
table=peq70.bank+lpg_dsp.bank+cz17_layout.bank+chip_layout.bank+bank+sine+tables
stock=load(Path('../firmware/Digitone_II_OS1.11.syx').read_bytes()).container.find(7).unpack()
for package,code in [(a,ob),(b,nb)]:
 rebuilt=op4_image.stream(stock,code,table,(before/'meter.bin').read_bytes(),(before/'lpg.bin').read_bytes())
 assert rebuilt==package.find(7).unpack()
print('Original and new DSP sections reconstructed exactly with identical guard, filters and bank PASS',flush=True)
# Run both actual ColdFire selectors. Verify not just the table but the transition at 320k.
import types
for rev,path in [(74,oldfile),(75,newfile)]:
 cf=types.ModuleType(f'cf{rev}')
 source=Path('scripts/op4_coldfire.py').read_text()
 source,n=re.subn(r"fw=load\(Path\('[^']+'\).read_bytes\(\)\)",f"fw=load(Path('{path}').read_bytes())",source)
 assert n==1
 exec(source,cf.__dict__)
 sy=json.loads((out/'hw41/symbols.json').read_text())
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
