from pathlib import Path
source=(Path(__file__).parent/'ui.py').read_text()
exec(source.split("show('pg');press(yes)")[0])
source=(Path(__file__).parent/'ui.py').read_text()
exec(source[source.index('def turn('):source.index('def heldcheck')])
for k in range(1,9):
 for delta in (1,-1,60,-60):
  ev=0x80091100;put(ev+12,k,delta&0xffffffff,0)
  call(rd(vt+68),view,ev)
assert row(snd)==baseline and ids()==[0]*8
for id in [*range(333,341),*range(350,369)]:assert call(rd(vt+140),view,id)&255==0
for id in range(1,321):assert call(rd(vt+140),view,id)&255==call(0x40064ccc,view,id)&255
press(left);turn(9,1);press(yes)
assert row(snd)[13]==0
press(yes);press(right);press(left);press(no)
press(right)
for i in range(9):turn(9,1)
press(yes);assert row(snd)[13]&0xf000==0x7000
press(left)
for i in range(9):turn(9,-1)
press(yes)
assert row(snd)==baseline and ids()==[0]*8
print('BYPASS ignores all 8 encoders including fast turns. Level encoder clamps both ends of FX list. PG editor, arrows, virtual lock exclusion and 320 original permissions PASS')
