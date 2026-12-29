import sys
from pathlib import Path
sys.argv.append("1")
exec(Path('scripts/perc63_test.py').read_text().split('def test(')[0])
changes=[]
for i in range(48):
 v=dr.defaults[0].copy()
 v[1]=i%4;v[5]=i*7%128;v[14]=127-i*5%128
 changes.append(v)
x,_=play(mem,changes[0],48,changes=changes,trigs=tuple(range(0,48,7)))
assert .05<max(map(abs,x))<1 and all(map(math.isfinite,x))
print('48 moving blocks, 7 strikes PASS')
