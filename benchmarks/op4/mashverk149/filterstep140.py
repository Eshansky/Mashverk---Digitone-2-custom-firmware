from pathlib import Path
exec(Path(__file__).with_name('filters_ui.py').read_text().split('from fx100 import filters')[0])
import json
sym=json.loads((y/'cf/hw41/symbols.json').read_text())
msg=0x80073000;sp=0x800eff00
def event(*a):pass
ex=Path(__file__).with_name('encoder111.py').read_text()
exec(ex[ex.index('def delta('):ex.index('def turn111(')])
for ft in [0,1,2,3,4,5,6,7,8,9,10,11]:
 if ft==11:page(1)
 else:u.mem_write(snd+223,bytes([ft]))
 rows=[ids()]
 print('filter',ft,rows)
 for j,r in enumerate(rows[0]):
  if not r:continue
  a=call(0x400c2418,r)
  assert a and a!=call(0x400c2418,0),(ft,r,a)
  if r!=410 and not 393<=r<=401:continue
  for d in [-1,1]:
   call(0x40037b74,ps,r,21<<8,0,0,1,1)
   put(sym['smp_func_held'],1)
   dx=delta(0,j,d)
   put(sym['smp_func_held'],0)
   exp=[0,32] if r not in (394,410) else [1,64]
   print('FUNC',r,d,dx)
   assert dx==(exp[d>0]-21)*256,(ft,r,d,dx)
assert rows[0][2]==410
print('PASS filters descriptors and snap')
