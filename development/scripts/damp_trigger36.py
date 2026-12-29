"""LPG, minimum attack, decay, sustain and release. Feed a steady test source."""
from pathlib import Path
src=Path('scripts/lpg_verify.py').read_text().split("if __name__")[0]
exec(src.replace('depth,delay,0,0,32,0,1','depth,delay,0,0,0,0,1'))
levels=[]
for d in (0,32,64,96,127):
 r=run(d,cut=0,depth=127,off=40,n=36)
 assert r[2][2]>60 and r[3][0]==0 and max(x[3] for x in r)>.05
 levels.append(r[-1][2])
assert all(a<b for a,b in zip(levels,levels[1:]))
print('ADSR 0, EQ source, opening at 24ms',levels)
