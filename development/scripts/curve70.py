"""Compare the active FLTR page pixels with the bilinear magnitude curve."""
from pathlib import Path
src=Path('scripts/track_eq70_test.py').read_text()
exec(src[:src.index('z=draw(peq70.defaults')].replace('png(name,[z],1,6)',''))
from math import log10
from random import Random
rng=Random(7024)
n=0;worst=0
for i in range(32):
 v=[rng.randrange(128) for _ in range(8)]
 z=draw(v,'test')
 for x in range(97):
  if any(abs(x-(p*96+63)//127)<3 for p in v[4:7]):continue
  total=0.
  for j in range(3):
   g=10**(peq70.db(v[j])/20)
   t=peq70.warp(x*127/96)/peq70.warp(v[4+j])
   u2=t*t if j==0 else (peq70.q(v[7 if j==1 else 3])*(t-1/t))**2
   total+=10*log10((u2+g)/(u2+1/g))
  expected=max(10,min(43,26+total*1.25))
  dist=min(abs(y-expected) for xx,y in z if xx==x+24 and 10<=y<=43)
  worst=max(worst,dist);n+=1
  assert dist<1.6,(x,dist,v,total)
print('Filter response',n,'samples max error',round(worst,3),'pixels PASS')
