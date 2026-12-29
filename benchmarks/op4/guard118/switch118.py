"""All 16 lanes exchange machines at trigger time. Inspect the peak memory inside the two builds."""
from timed118 import *
import csv
print('HW118',hashlib.sha256(hw118.syx.read_bytes()).hexdigest())
with open(p/'switch.csv','w') as f:
 rows=csv.writer(f)
 rows.writerow('disp block slot key old_peak new_peak old_last new_last old_skips new_skips'.split())
 for disp in (False,True):
  a,b=Run(),Run(hw118); left,right=capture(a.x),capture(b.x)
  resets=0;peak=0
  for j in range(192):
   raw=scene(16,j,16,'swap',disp,0)
   old=a.go(raw);new=b.go(raw);peak=max(peak,new)
   assert not a.r(G.SKIPS) and not b.r(G.SKIPS)
   assert len(measure(b))==16
   main,voices=verify(a.x,b.x,left,right)
   assert not a.r(G.BLOWN_COUNT)
   for i in range(16):
    kind=(i+j//3)%2
    if j%3==0:
     for x in (a,b):
      assert x.peaks(16)[i]==x.raw[kind] and x.costs(16)[i]==x.raw[kind]//2,(disp,j,i,x.peaks(16)[i],x.costs(16)[i])
     resets+=1
    rows.writerow([int(disp),j,i,16+kind,a.peaks(16)[i],b.peaks(16)[i],a.costs(16)[i],b.costs(16)[i],a.r(G.SKIPS),b.r(G.SKIPS)])
  print('Disperser',disp,'concurrent initializations',resets,'peak',peak,'raw peaks and half-seeds verified, bit-exact audio PASS',flush=True)
print('Switches PASS')
