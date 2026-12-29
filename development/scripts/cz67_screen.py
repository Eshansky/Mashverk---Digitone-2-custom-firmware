from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=9;page=0;init(t)
frames=[]
for j in (5,7):
 x=33+26*(j-4);seen=set()
 for v in range(cz.top[j]+1):
  words[oid[j]]=raw(j,v)
  p=render()
  seen.add(frozenset(p))
  if v in (0,cz.top[j]//2,cz.top[j]):
   locked=[oid[j]];inv=render();locked=[]
   assert inv^p=={(x+dx,y) for dx in range(-11,12) for y in range(26)}
 print(j,len(seen),'images')
 assert len(seen)>8
 words[oid[j]]=raw(j,cz.defaults[j])
png('CZ67',[render()],1,6)
