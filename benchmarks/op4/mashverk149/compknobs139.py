"""Native knob step, CW/CCW, parameter screen IDs and the insert value lanes."""
from pathlib import Path
exec(Path(__file__).with_name('panels138.py').read_text().split('for k in (6,7,8):')[0])
press(yes)
for _ in range(9):press(up)
for _ in range(8):press(down)
press(yes)
order=[0,2,3,6,1,5,4,7]
assert ids()==[402+j for j in order]
msg=0x80073000;sp=0x800eff00
def event(*a):pass
ex=Path(__file__).with_name('encoder111.py').read_text()
exec(ex[ex.index('def delta('):ex.index('def turn111(')])
rows=[ids()]
print('COMP',ids())
for i,j in enumerate(order):
 rid=402+j
 companion=call(0x400c2418,rid)
 ref=[150,151,152,153,154,150,157,158][i]
 assert companion==call(0x400c2418,ref),(i,rid,hex(companion),hex(call(0x400c2418,ref)))
 for sign in (1,-1):
  setval(rid,64)
  qs=[delta(0,i,sign*6)for _ in range(4)]
  assert sum(qs)*sign>0,(i,sign,qs)
  raw=max(0,min(127,64+(sum(qs)>>8)))
  setval(rid,raw)
  assert (row(snd)[13 if j==7 else 8+j+(j>=5)]&127)==raw
  print(i,rid,ref,qs,raw)
print('PASS A-H descriptor matches native compressor knob curves, applied both ways')
