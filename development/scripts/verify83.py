"""Only guard data may differ from HW82. Reconstruct the expected DDR bytes independently."""
from pathlib import Path
import hashlib,struct,json,types
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.perc import program as P, guard as G, costs
from dnfw.waverider import dsp as D
from hw21_weights import weights
from measure82 import calibrate,rows
import op4_image,fast81

assert __debug__
old=Path('../builds/HW82')
before=Path('../backups/pre-hw83')
out=Path('../benchmarks/op4')
new=Path('../builds/OP4-HW83-candidate.syx')
data=new.read_bytes()
ref=(old/'DN2-HW82-OS1.11.syx').read_bytes()
sha=hashlib.sha256(data).hexdigest()
prior=hashlib.sha256(ref).hexdigest()
assert prior=='647a0c6ba97e33d3abd52431d773afa15dfcc6a541fc85db89b356efed31fd8e'
print('HW82',prior,'HW83',sha,flush=True)
for path in ('src/dnfw/perc/guard.py','src/dnfw/perc/program.py','scripts/op4_dsp.py','scripts/fast81.py','scripts/hw21_weights.py'):
 assert Path(path).read_bytes()==(before/Path(path).name).read_bytes()
for n in ('op4-code.bin','op4.asm','hw41/meter.bin','hw41/lpg.bin','hw41/env.json','hw41/symbols.json'):
 assert (out/n).read_bytes()==(before/Path(n).name).read_bytes(),n
a,b=[load(x).container for x in (ref,data)]
for k in (2,3,4,5,8):assert a.find(k)==b.find(k)
prev=a.find(7).unpack()
stream=b.find(7).unpack()
assert prev==(before/'op4.bin').read_bytes() and stream==(out/'op4.bin').read_bytes()
op4_image.md_only()
fast81.check(stream)
assert (G.PERC_IDLE_FLOOR,G.CHANGE_COST,G.RESET_COST,G.FORGIVE,P.STEAL_STRIKES,P.MNM_BUDGET)==(12000,4000,36000,64,3,1000000)
peaks={ty:max(cost.values()) for ty,cost in calibrate().items()}
logs=sorted((old/'checks').glob('82-*.log'))
assert len(logs)==32
for f in logs:
 assert prior in f.read_text().splitlines()[0] and f.read_text().splitlines()[-1]=='DONE'
 for row in rows(f):
  for i,ticks,skip in row['measured']:
   t=row['types'][i]
   assert not skip
   peaks[t]=max(peaks[t],ticks)
assert peaks==op4_image.guard_peaks()==P.CUSTOM_COSTS
assert P.MACHINE_TYPE==5 and set(peaks)==set(range(5,15))
orig=list(struct.unpack('<160I',bs.read_span(prev,D.WORST_DDR,640)))
expected=orig[:]
assert orig[128]==60000+(1<<24) and orig[138]==40902+(1<<24)
expected[128]=60000
expected[:128]=[peaks[5]]*128
for ty,peak in peaks.items():
 expected[128+ty]=peak
 print('ID',ty,'old',orig[0 if ty==5 else 128+ty]&0xffffff,'new',peak,'static',weights[ty])
blob=struct.pack('<160I',*expected)
assert bs.read_span(stream,D.WORST_DDR,640)==blob==costs.table_bytes()
assert all(expected[idx]==60000+(1<<24) for idx in [129,130,131,132,*range(143,160)])
restored=bytearray(prev)
bs.write_span(restored,D.WORST_DDR,blob)
assert restored==stream
print('Only WORST_DDR changed:',sum(x!=y for x,y in zip(prev,stream)),'bytes. DSP code, coefficients, stock and static weights identical PASS',flush=True)
cf=types.ModuleType('cf83')
exec(Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW83'),cf.__dict__)
assert cf.fw.container.find(3)==b.find(3)
sy=json.loads((out/'hw41/symbols.json').read_text())
assert [cf.rd(sy['gr_weight']+i*4) for i in range(15)]==[weights.get(i,0) for i in range(15)]
def setkit(ids):
 for i,ty in enumerate(ids+[4]*(16-len(ids))):
  cf.u.mem_write(cf.kit+52+1163*i+222,bytes([ty]))
 assert cf.call(sy['gr_kit_total'])==sum(weights.get(k,0) for k in ids)
def allowed(t,ty):return cf.call(sy['gr_allowed'],t,ty)
for ty in range(15):
 setkit([])
 for n in range(1,17):
  cost=weights.get(ty,0)*n
  assert allowed(n-1,ty)==int(cost<=320000)
  cf.u.mem_write(cf.kit+52+1163*(n-1)+222,bytes([ty]))
  assert cf.call(sy['gr_kit_total'])==cost
for target,ids in [(319999,[6]*3+[7]*2+[8,11,13,5]+[6]*6),(320003,[6]*4+[9]*2+[11,12]+[5]*2+[6]*5+[9])]:
 assert sum(weights[k] for k in ids)==target
 setkit(ids[:-1])
 assert allowed(len(ids)-1,ids[-1])==int(target<=320000)
setkit([7]*14)
assert not allowed(14,7) and allowed(14,13) and not allowed(14,14)
setkit([7]*11+[14,11,12,13])
assert allowed(15,7)
print('ColdFire 240 decisions, 240 totals, 319999 accepted, 320003 refused, 320000 threshold and 14 WAVE tracks PASS')
