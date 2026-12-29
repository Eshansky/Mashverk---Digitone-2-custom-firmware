"""Verify HW82 changes are confined to the two arrays and exercise the real selector."""
import hashlib, json, struct, types
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.perc import program as P
from dnfw.waverider import dsp as D
from op4_dsp import SLOT_COSTS,SLOT_PEAKS
from hw21_weights import weights
from measure82 import calibrate,BASE
import fast81,op4_image
assert __debug__
out=Path('../benchmarks/op4')
before=Path('../backups/pre-hw82')
oldfile=Path('../builds/HW81/DN2-HW81-OS1.11.syx')
newfile=Path('../builds/OP4-HW82-candidate.syx')
hashes=[hashlib.sha256(f.read_bytes()).hexdigest() for f in (oldfile,newfile)]
assert hashes[0]==BASE
print(*hashes,flush=True)
a,b=[load(f.read_bytes()).container for f in (oldfile,newfile)]
for k in (2,4,5,8):assert a.find(k)==b.find(k)
assert a.find(7).unpack()==(before/'op4.bin').read_bytes()
assert b.find(7).unpack()==(out/'op4.bin').read_bytes()
for path in ('src/dnfw/perc/guard.py','src/dnfw/perc/costs.py','src/dnfw/perc/program.py','scripts/fast81.py'):
 assert Path(path).read_bytes()==(before/Path(path).name).read_bytes()
for n in ('op4-code.bin','op4.asm','hw41/meter.bin','hw41/lpg.bin','hw41/env.json','hw41/symbols.json'):
 assert (out/n).read_bytes()==(before/Path(n).name).read_bytes(),n
op4_image.md_only()
measured=calibrate()
assert SLOT_PEAKS=={k:max(r.values()) for k,r in measured.items()}
assert P.MNM_BUDGET==1000000 and set(P.MNM_TYPES)==set(SLOT_COSTS)==set(weights)==set(range(5,15))
assert SLOT_COSTS==weights=={k:(5*v+3)//4 for k,v in SLOT_PEAKS.items()}
assert min(weights.values())>0 and max(weights.values())*16<P.MNM_BUDGET
fast81.check(b.find(7).unpack())
def table(d,order,count):
 return struct.pack(order+str(count)+'I',*(d.get(t,0) for t in range(count)))
prev={}
exec((before/'hw21_weights.py').read_text(),prev)
oldcost={}
source=(before/'op4_dsp.py').read_text()
exec(source[source.index('SLOT_PEAKS = '):source.index('def build(stream):')],oldcost)
oldcost=oldcost['SLOT_COSTS']
raw=bytearray(a.find(7).unpack())
addr=D.dm_to_load(fast81.COST)
assert bs.read_span(raw,addr,64)==table(oldcost,'<',16)
bs.write_span(raw,addr+20,table(weights,'<',16)[20:60])
assert raw==b.find(7).unpack()
print('Only static DSP array changed PASS')
raw=a.find(3).unpack()
oldtable=table(prev['weights'],'>',15)
assert raw.count(oldtable)==1
assert raw.replace(oldtable,table(weights,'>',15))==b.find(3).unpack()
print('Only ColdFire gr_weight changed PASS')
# At most 16 slots. A light replacement must also work in over-budget kits.
def nearby(w):
 from itertools import combinations_with_replacement
 half={0:()}
 for n in range(1,9):
  for ids in combinations_with_replacement(w,n):
   s=sum(w[i] for i in ids)
   half.setdefault(s,ids)
 import bisect
 totals=sorted(half)
 # Exhaust every multiset of up to 16 tracks as two unordered groups
 # of up to eight, including fewer than 16 nonzero weights.
 found={}
 for s,ids in half.items():
  ix=bisect.bisect_right(totals,320000-s)
  for n in (ix-1,ix):
   if 0<=n<len(totals) and s+totals[n]:
    found[s+totals[n]]=ids+half[totals[n]]
 below=max(v for v in found if v<=320000)
 above=min(v for v in found if v>320000)
 print('Closest attainable totals',below,above)
 found={k:found[k] for k in sorted({below,above,319999,320000,320001}) if k in found}
 return found
for rev,path,prices in [(81,oldfile,prev['weights']),(82,newfile,weights)]:
 cf=types.ModuleType(f'cf{rev}')
 source=Path('scripts/op4_coldfire.py').read_text().replace('HW74',f'HW{rev}')
 if rev==81:source=source.replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw82/env.json')
 exec(source,cf.__dict__)
 sy=json.loads((before/'symbols.json' if rev==81 else out/'hw41/symbols.json').read_text())
 assert [cf.rd(sy['gr_weight']+i*4) for i in range(15)]==[prices.get(i,0) for i in range(15)]
 def setkit(kit):
  assert len(kit)<=16
  for i,t in enumerate(list(kit)+[4]*(16-len(kit))):
   cf.u.mem_write(cf.kit+52+1163*i+222,bytes([t]))
  assert cf.call(sy['gr_kit_total'])==sum(prices.get(k,0) for k in kit)
 def allowed(track,ty):
  return cf.call(sy['gr_allowed'],track,ty)
 for ty in range(15):
  setkit([])
  for n in range(1,17):
   price=prices.get(ty,0)
   assert allowed(n-1,ty)==int(n*price<=320000),(ty,n)
   cf.u.mem_write(cf.kit+52+1163*(n-1)+222,bytes([ty]))
   assert cf.call(sy['gr_kit_total'])==price*n
 print('HW',rev,'MACHINE SEL 240 totals and 240 admissions PASS',flush=True)
 setkit([6]*16)
 assert allowed(0,4)==1 and allowed(1,13)==1 and allowed(2,6)==1
 kits=nearby(prices)
 for target,kit in kits.items():
  setkit(kit[:-1])
  assert allowed(len(kit)-1,kit[-1])==int(target<=320000)
  print(rev,target,kit,'accepted' if target<=320000 else 'denied',flush=True)
 assert {319999,320000,320001}<=kits.keys() or rev==82
 if not {319999,320000,320001}<=kits.keys():
  # Boundary tests on a disposable emulator only. The identical code with
  # HW81 weights has exact kit witnesses even if prices no longer sum to these numbers.
  assert rev==82
  cf.u.mem_write(sy['gr_weight'],table(prev['weights'],'>',15))
  prices=prev['weights']
  kits=nearby(prices)
  assert len(kits)==3
  for target,kit in kits.items():
   setkit(kit[:-1])
   assert allowed(len(kit)-1,kit[-1])==int(target<=320000)
  cf.u.mem_write(sy['gr_weight'],table(weights,'>',15));prices=weights
  print('Boundary replay with reference weights in emulator only')
 setkit([14,11,12,13]+[7]*11)
 ok=allowed(15,7)
 total=sum(prices[i] for i in [14,11,12,13]+[7]*12)
 assert ok==int(total<=320000)
 print('HW',rev,'mixed 12 WAVE',total,'admission',ok)
 assert ok==int(rev==82)
 # Test a replacement while exactly 14 WAVE slots are occupied.
 if rev==82:
  setkit([7]*14)
  assert not allowed(14,7) and allowed(14,13) and not allowed(14,14)
  setkit([7]*14+[13])
  assert not allowed(15,14)
  assert allowed(0,10)
  print('14 WAVE, 15th WAVE denied, KICK refused by 90, EP accepted, lighter replacement PASS')
print('CPU Guard and GR_LIMIT 320000 unchanged PASS')
