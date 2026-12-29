"""Check the packed HW76 SHARC route fix against HW75, including zero-fill regions."""
import hashlib
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as d
from dnfw.perc import program as p
from op4_dsp import SLOT_COSTS
import op4_image
from hw21_weights import weights
assert __debug__
before=Path('../backups/pre-hw76')
out=Path('../benchmarks/op4')
old=Path('../builds/HW75/DN2-HW75-OS1.11.syx').read_bytes()
new=Path('../builds/OP4-HW76-candidate.syx').read_bytes()
def sha(x): return hashlib.sha256(x).hexdigest()
assert sha(old)=='a16f9d660fb9c28a5ed229cfd7b34d98fe5d56a20f1fa7b03cce6e5c84e8275d'
print('HW75',sha(old),'HW76',sha(new))
a,b=[load(x).container for x in [old,new]]
for k in (5,2,3,4,8):assert a.find(k).unpack()==b.find(k).unpack(),k
print('ColdFire and all non-DSP sections identical')
for f in ['src/dnfw/perc/guard.py','src/dnfw/perc/costs.py','src/dnfw/perc/program.py','scripts/hw21_weights.py','scripts/op4_dsp.py']:
 assert Path(f).read_bytes()==(before/Path(f).name).read_bytes(),f
for f in ['op4.asm','op4-code.bin','hw41/meter.bin','hw41/lpg.bin']:
 assert (out/f).read_bytes()==(before/Path(f).name).read_bytes(),f
op4_image.md_only()
assert p.MNM_BUDGET==1000000 and p.CUSTOM_COSTS=={13:12000,14:12000}
assert set(SLOT_COSTS)==set(p.MNM_TYPES)==set(weights)==set(range(5,15))
orig,target=[pkg.find(7).unpack() for pkg in (a,b)]
assert orig==(before/'op4.bin').read_bytes()
assert target==(out/'op4.bin').read_bytes()
origin=d.dm_to_load(d.LOOKUP16_DM)
routes=op4_image.synth_lookup()
assert len(routes)==4*(d.MACHINE_TYPES+1)
assert bs.read_span(target,origin-4,len(routes))==routes
for ty in range(-1,d.MACHINE_TYPES):
 slot=int.from_bytes(bs.read_span(target,origin+4*ty,4),'little')
 assert slot==([0,1,2,3,4][ty] if 0<=ty<5 else 5 if 5<=ty<=14 else 0)
# Recovery of every loaded byte is independent of loader block boundaries.
x,y=map(bs.load_regions,(orig,target))
assert [(a,len(v)) for a,v in x]==[(a,len(v)) for a,v in y]
delta=[(a+j,l,r) for (a,v),(_,w) in zip(x,y) if v!=w for j,(l,r) in enumerate(zip(v,w)) if l!=r]
assert delta==[(origin+4*ty,0,5) for ty in (13,14)],delta[:20]
print('SHARC changes',[(hex(k-d.LOAD_ALIAS),l,r) for k,l,r in delta])
print('All other SHARC bytes, CPU Guard, weights, memory ranges identical. DSP stream sizes',len(orig),len(target))
# The position of the fill block changes by eight bytes. No other loader edits.
x,y=map(lambda z:bs.walk(z).blocks,(orig,target))
assert len(x)==len(y)
different=[(v,w) for v,w in zip(x,y) if orig[v.offset:v.end]!=target[w.offset:w.end]]
assert len(different)==2
(r0,r1),(z0,z1)=different
assert r0.target==r1.target==origin-4 and r1.count-r0.count==8
assert z0.target+z0.count==z1.target+z1.count and z1.target-z0.target==8
assert z0.flags==z1.flags==bs.FLAG_FILL and z0.argument==z1.argument==0
print('Only synth routing payload and adjacent zero fill differ. PASS')
