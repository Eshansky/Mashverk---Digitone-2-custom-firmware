"""Compare rendered HW26 and HW37 on the same fixtures, including CHIP controls."""
from pathlib import Path
import sys
base=Path('scripts/grid25_test.py').read_text().split('frames=[]')[0]
def capture(version):
 scope={}
 for name in ('op4_coldfire','preview23'):
  code=Path('scripts/'+name+'.py').read_text().split('from collections')[0].replace('HW37',version.upper()).replace('hw37',version).replace('from op4_coldfire import *','')
  if name=='op4_coldfire':exec(code,scope)
  else:scope['src']=code
 exec(base[base.index('src=src.replace'):],scope)
 exec("""
out=[]
for t,n in [(6,6),(8,4)]:
 init(t)
 if t==6:
  for page in range(n):out.append(render())
 else:
  page=3
  for d in range(5):
   words[oid[28]]=raw(28,d)
   p=render()
   out.append({(x,y) for x,y in p if y<35 or d==0})
""",scope)
 return scope['out']
a,b=capture('hw26'),capture('hw37')
assert a==b,[len(x^y) for x,y in zip(a,b)]
print('OP-4, CHIP macro controls and WAVE target match HW26 pixels')
