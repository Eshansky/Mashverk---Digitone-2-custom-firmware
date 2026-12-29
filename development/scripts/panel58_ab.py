"""Compare ColdFire queue and setter results against the actual HW57 release."""
from pathlib import Path
src=Path('scripts/op4_coldfire.py').read_text()+'\n'+Path('scripts/panel48.py').read_text().split('total=0')[0].replace('from op4_coldfire import *','')
src+='\ndef select(t):'+Path('scripts/snap55_panel.py').read_text().split('def select(t):')[1].split('event(17,1)')[0]
old=src.replace('OP4-HW63-candidate.syx','HW57/DN2-HW57-OS1.11.syx').replace('../benchmarks/op4/hw41/symbols.json','../backups/pre-hw58/symbols.json')
a={};b={}
exec(old,a);exec(src,b)
for func in (0,1):
 total=0
 for h in (a,b):h['event'](17,func)
 for t,n in zip(range(5,15),[16,48,22,32,40,32,16,16,16,16]):
  for h in (a,b):h['select'](t)
  for j in range(n):
   for d in (-127,-1,1,127):
    for x in (4,63,100):
     v=x<<8
     if t==6:
      if j>=40:v=0x4200+(x%10 if j<44 else x)
      else:
       op=a['op'];v=op.raw(j,x%(op.tops[j]+1))
     vals=[h['turn'](j,v,d) for h in (a,b)]
     if func and t==12 and j==12:
      from snap55_ref import anchor
      assert vals[1]==anchor(x,1 if d>0 else -1,[0,32,64,96,127])<<8,vals
      continue
     assert vals[0]==vals[1],(t,j,func,x,d,vals)
     total+=1
 print('HW57 identical',func,total,flush=True)
