from pathlib import Path
exec(Path(__file__).with_name('ui.py').read_text().split("show('pg');press(yes)")[0])
from fx100 import fx
for k in (6,7):
 press(yes)
 for _ in range(7):press(up)
 for _ in range(k):press(down)
 show('menu'+str(k))
 press(yes)
 print('fx',k,ids())
 assert ids()==list(range(377+(k-6)*8,385+(k-6)*8))
 show('fx'+str(k))
 for j,param in enumerate(fx[k-3][1]):
  id=377+8*(k-6)+j
  assert (row(snd)[13 if j==7 else 8+j+(j>=5)]&127)==param[3],(k,j,row(snd),param)
  for n in (0,param[2],param[3]):
   setval(id,n)
   assert (row(snd)[13 if j==7 else 8+j+(j>=5)]&127)==n
   assert pixels(handler())
print('FX graphics PASS')
