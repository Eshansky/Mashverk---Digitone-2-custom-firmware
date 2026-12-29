from pathlib import Path
exec(Path(__file__).with_name('compknobs139.py').read_text().split('press(yes)')[0])
import json
sym=json.loads((y/'cf/hw41/symbols.json').read_text())
msg=0x80073000;sp=0x800eff00
def event(*a):pass
ex=Path(__file__).with_name('encoder111.py').read_text()
exec(ex[ex.index('def delta('):ex.index('def turn111(')])
checked=0
for menu in range(1,9):
 press(right)
 for _ in range(9):press(up)
 for _ in range(menu):press(down)
 press(yes)
 rows=[ids()]
 for j,r in enumerate(rows[0]):
  if not r: continue
  ref=call(0x400c2418,r)
  assert ref and ref!=call(0x400c2418,0),(r,ref)
  checked+=1
  if r not in [350,352,*range(353,393),*range(402,410)] or r in (389,365,366,383,404,405):continue
  for k in (-1,1):
   setval(r,21)
   put(sym['smp_func_held'],1)
   dx=delta(0,j,k)
   put(sym['smp_func_held'],0)
   exp=(0 if k<0 else 63) if r==350 else ((1 if k<0 else 64)if r in (359,378,382) else (0 if k<0 else 32))
   assert dx==(exp-21)*256,(menu,j,r,dx,exp)
 print('INSERT',menu,rows[0])
print('PASS',checked,'populated controls')
