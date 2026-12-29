"""Compare ColdFire queue and setter results against the actual HW54 release."""
from pathlib import Path
src=Path('scripts/op4_coldfire.py').read_text()+'\n'+Path('scripts/panel48.py').read_text().split('total=0')[0].replace('from op4_coldfire import *','')
src+='\ndef select(t):'+Path('scripts/snap55_panel.py').read_text().split('def select(t):')[1].split('event(17,1)')[0]
old=src.replace('OP4-HW55-candidate.syx','HW54/DN2-HW54-OS1.11.syx').replace('../benchmarks/op4/hw41/symbols.json','../builds/HW55/checks/reference/benchmarks/op4/hw41/symbols.json')
a={};b={}
exec(old,a);exec(src,b)
env={5:[1,2,3,4,9,12],6:[0,2,3,6,7,*[j for j in range(8,40) if j%8 in (0,1,4,5,6,7)]],7:[16],8:[12,14,19,21,28,29,30],9:[2,3,7,*range(12,40)],10:[11,16,17,18,19,20,21,22,27,29,30],13:[1,6],14:[2,3,4,5,6,8,10,13,15]}
env[11]=env[12]=env[5]
for func in (0,1):
 total=0
 for h in (a,b):h['event'](17,func)
 for t,n in zip(range(5,15),[16,48,22,32,40,32,16,16,16,16]):
  for h in (a,b):h['select'](t)
  for j in (env[t] if func else range(n)):
   for d in (-127,-1,1,127):
    for x in (4,63,100):
     v=x<<8
     if t==6:
      if j>=40:v=0x4200+(x%10 if j<44 else x)
      else:
       op=a['op'];v=op.raw(j,x%(op.tops[j]+1))
     vals=[h['turn'](j,v,d) for h in (a,b)]
     assert vals[0]==vals[1],(t,j,func,x,d,vals)
     total+=1
 print('HW54 identical',func,total,flush=True)
