from pathlib import Path
exec(Path('scripts/drum56_pixels.py').read_text().split('pairs=')[0])
set_drum(5);frames=[]
for k in [1,2,3]:
 words[oid[1]]=dr.raw(1,k)
 for page in [0,1]:
  locked=[];p=render();frames.append(p)
  for i in range(8):
   locked=[oid[page*8+i]];q=render();x=33+26*(i%4);y=27 if i<4 else 0
   assert q^p=={(x+dx,y+dy) for dx in range(-11,12) for dy in range(26)},(k,page,i)
locked=[]
for i in [0,1]:
 assert len({frozenset((x,y) for x,y in p if abs(x-(85 if i else 59))<=11 and y<7) for p in frames[i::2]})==3
png('PERC',frames,2,4)
page=1;frames=[]
for ty in (5,11,12):
 set_drum(ty)
 for lp,hp in [(127,0),(90,40),(64,64),(30,70),(0,127)]:
  words[oid[10]]=lp<<8;words[oid[11]]=hp<<8
  p=render()
  if ty==5:frames.append(p)
  for locks in [[10],[11],[10,11]]:
   locked=[oid[j] for j in locks];q=render();locked=[]
   assert p^q=={(85+26*(j-10)+dx,y) for j in locks for dx in range(-11,12) for y in range(27,53)}
 for j in (10,11):
  states=set()
  for v in range(128):
   words[oid[j]]=v<<8
   q=render()
   assert all(74<=x<=122 and 35<=y<=51 for x,y in p^q)
   states.add(frozenset(q))
  assert len(states)==45
png('BAND',frames,1,3)
print('PERC 48 locks, 768 filter positions and 45 filter lock masks PASS')
