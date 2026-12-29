from build117 import *
import types, itertools
import candidate117 as hw
print('HW117',sha(hw.syx.read_bytes()));validate(load(hw.syx.read_bytes()).container)
checks=[]
for rev,file,w in [(116,old,prev),(117,hw.syx,weights())]:
 cfmod=types.ModuleType('coldsel')
 base=Path('scripts/op4_coldfire.py').read_text().replace('../benchmarks/op4/hw41/',str(v/'cf/hw41')+'/')
 exec(base.replace('../builds/OP4-HW74-candidate.syx',str(file)),cfmod.__dict__)
 assert [cfmod.rd(sym['gr_weight']+4*i) for i in range(18)]==list(w)
 def check(ids):
  tot=sum(w[t]for t in ids)
  src=ids[:-1]+[4]*(17-len(ids))
  for i,t in enumerate(src):cfmod.u.mem_write(cfmod.kit+52+1163*i+222,bytes([t]))
  assert cfmod.call(sym['gr_kit_total'])==tot-w[ids[-1]]
  got=cfmod.call(sym['gr_allowed'],len(ids)-1,ids[-1])
  assert got==int(tot<=352000),(rev,ids,tot,got)
  checks.append((rev,*[ids.count(t) for t in [6,7,16,17]],tot,got))
  return tot,got
 for k in range(18):
  for n in range(1,17): check([k]*n)
 for op in range(17):
  for wave in range(17-op):
   for vec in range(17-op-wave):check([6]*op+[7]*wave+[16]*vec+[17]*(16-op-wave-vec))
 for k in (16,17):
  for n in (0,8,11,12,13):
   print(rev,n,'x OP4 +',16-n,'x',k,check([6]*n+[k]*(16-n)))
 for tgt,kit in [(352000,[14,12,11,9]+[7]*3+[6]*9),(352003,[14,9,8]+[7]*7+[6]*6)]:
  assert check(kit)==(tgt,int(tgt==352000))
with open(p/'selector.csv','w')as f:
 out=csv.writer(f);out.writerow('hw op4 wave vector spectral cost allowed'.split());out.writerows(checks)
print(len(checks),'selector comparisons, 352000 accepted, 352003 rejected PASS')
