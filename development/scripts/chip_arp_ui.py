"""Measure real stock markers on the CHIP ARP page. Order is the editor's."""
from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=8
init(t)
page=2
for d in range(4):
 for length in range(1,5):
  for offsets in [(3,7,12),(-64,12,63),(0,0,0),(3,-4,-1)]:
   for j,val in enumerate([i+64 for i in offsets]+[length-1,48,d]):
    words[oid[16+j]]=raw(16+j,val)
   p=render()
   extent=max([6]+[abs(i) for i in offsets[:length-1]])
   for i,n in enumerate(offsets):
    x=33+26*i
    rows={y for a,y in p if a==x+2 and y>=35}
    if i>=length-1:
     assert not rows
     continue
    h=43+(0 if not n else (1 if n>0 else -1)*max(1,(abs(n)*6+extent//2)//extent))
    assert rows==set(range(h-2,h+3)),(d,length,n,rows,h)
    assert ((x,h) in p)==(n%12==0)
print('64 ARP combinations, signed heights, octave markers and disabled steps OK')
