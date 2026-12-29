"""ColdFire kit selector on HW86. Vary only the comparison in emulator RAM."""
from pathlib import Path
import csv,hashlib,types,json
from verify86 import CANDIDATE,OUT,SHA
from guard86_trials import DIR
from hw21_weights import weights
assert __debug__
LIMITS=(300000,320000,330000,350000,352000,360000,380000,391000,400000,404000,420000,430080,440000)
NAMES=['FM TONE','FM DRUM','WAVETONE','SWARMER','MIDI','PERC','OP-4','WAVE','CHIP','CZ PHASE','WEST','SNARE','METAL','EP-73','KICK']
MIXES={'12W+drums':[7]*12+[14,11,12,13], '4O+12W':[6]*4+[7]*12,
       '8O+8W':[6]*8+[7]*8,'12O+4W':[6]*12+[7]*4,'14W+2M':[7]*14+[4]*2,
       '11O+5M':[6]*11+[4]*5,'8O+6W':[6]*8+[7]*6,'14O+2W':[6]*14+[7]*2}
def total(kit):return sum(weights.get(t,0) for t in kit)
def csvfile(name,header,rows):
 with (DIR/name).open('w',encoding='utf-8-sig',newline='') as fd:
  w=csv.writer(fd);w.writerow(header);w.writerows(rows)

def run():
 assert hashlib.sha256(CANDIDATE.read_bytes()).hexdigest()==SHA
 cf=types.ModuleType('cf86')
 code=Path('scripts/op4_coldfire.py').read_text()
 assert code.count('HW74')==1
 exec(code.replace('HW74','HW86'),cf.__dict__)
 symbols=json.loads((OUT/'hw41/symbols.json').read_text())
 assert [cf.rd(symbols['gr_weight']+i*4) for i in range(15)]==[weights.get(i,0) for i in range(15)]
 addr=symbols['gr_allowed'];end=symbols['gr_visible']
 orig=bytes(cf.u.mem_read(addr,end-addr))
 pattern=bytes.fromhex('0c800004e2006394')
 assert orig.count(pattern)==1
 offset=orig.index(pattern)+2
 def select(k):
  cf.put(addr+offset,k)
  cf.u.ctl_remove_cache(addr,end)
  assert bytes(cf.u.mem_read(addr,end-addr))==orig[:offset]+k.to_bytes(4,'big')+orig[offset+4:]
 def fill(kit):
  assert len(kit)<=16
  for i,t in enumerate(kit+[4]*(16-len(kit))):cf.u.mem_write(cf.kit+52+1163*i+222,bytes([t]))
  assert cf.call(symbols['gr_kit_total'])==total(kit)
 decisions=[]
 def check(k,kit,idx,t,case):
  fill(kit)
  old=(kit+[4]*16)[idx]
  want=total(kit)-weights.get(old,0)+weights.get(t,0)
  before=cf.rd(symbols['gr_refused'])
  actual=cf.call(addr,idx,t)
  assert cf.rd(symbols['gr_total'])==want
  assert cf.rd(symbols['gr_refused'])==before+1-actual
  assert actual==int(want<=k or weights.get(t,0)<=weights.get(old,0)),(k,case,idx,old,t,want,actual)
  decisions.append([k,case,idx+1,old,t,total(kit),want,actual])
  return actual
 def build(k,kit,name):
  for i,t in enumerate(kit):
   if not check(k,kit[:i],i,t,name):return i
  return len(kit)
 grid=[];boundaries=[]
 try:
  for k in LIMITS:
   select(k)
   row=[k]
   for t in range(15):
    passes=[check(k,[t]*i,i,t,NAMES[t]) for i in range(16)]
    assert passes==sorted(passes,reverse=True)
    row.append(sum(passes))
   for name,kit in MIXES.items():
    admitted=build(k,kit,name)==len(kit)
    assert admitted==(total(kit)<=k)
    row.append(int(admitted))
   # All 17 mixtures of OP-4 and WAVE on 16 tracks, both orders.
   for n in range(17):
    m=[6]*n+[7]*(16-n)
    for ids in [m,m[::-1]]:
     assert check(k,ids[:-1],15,ids[-1],f'{n}O+{16-n}W')==int(total(m)<=k)
   for old,new in [(6,6),(6,7),(6,4),(7,6),(7,14),(7,7)]:
    check(k,[old]*16,8,new,'replacement')
   grid.append(row)
   print(k,'OP4',row[7],'WAVE',row[8],'8+8',row[18],flush=True)
  for kit in [[6]*n for n in range(11,17)]+[[7]*n for n in range(14,17)]+[MIXES[x] for x in ('4O+12W','8O+8W','12O+4W')]:
   mark=total(kit)
   values=[]
   for k in (mark-1,mark,mark+1):
    select(k)
    values.append(check(k,kit[:-1],len(kit)-1,kit[-1],'boundary'))
   assert values==[0,1,1]
   boundaries.append([kit.count(6),kit.count(7),mark,*values])
 finally:
  select(320000)
 assert bytes(cf.u.mem_read(addr,end-addr))==orig
 assert not check(320000,[7]*14,14,7,'reset')
 assert hashlib.sha256(CANDIDATE.read_bytes()).hexdigest()==SHA
 csvfile('selector.csv',['limit']+NAMES+list(MIXES),grid)
 csvfile('boundaries.csv',['OP4','WAVE','cost','below','exact','above'],boundaries)
 csvfile('decisions.csv',['limit','test','track','old','new','before','after','admitted'],decisions)
 print('PASS',len(decisions),'decisions',len(boundaries),'thresholds, original 320000 restored',SHA)
if __name__=='__main__':run()
