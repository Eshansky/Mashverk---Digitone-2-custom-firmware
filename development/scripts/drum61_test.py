from pathlib import Path
exec(Path('scripts/drum56_pixels.py').read_text().split('pairs=')[0])
frames=[];count=0
def check_lock(j,p):
 global locked
 locked=[oid[j]];inv=render();locked=[]
 x=33+26*(j%4);y=27 if j%8<4 else 0
 assert inv^p=={(x+dx,y+dy) for dx in range(-11,12) for dy in range(26)}
for ty in (5,11,12):
 set_drum(ty);page=0
 for k in range(4):
  words[oid[1]]=dr.raw(1,k)
  p=render()
  edges={(a,b) for a,b in p if 48<=a<=70 and b>=33 and (abs(a-59)>=10 or abs(b-43)>=6)}
  expected={(a,b) for a in range(49,70) for b in (36,50)}|{(a,b) for a in (48,70) for b in range(37,50)}
  assert edges==expected,(ty,k,edges^expected)
  check_lock(1,p)
  if k==(1 if ty==5 else 0):frames.append(p)
 page=1
 if ty!=12:
  words[oid[12]]=127<<8
  if ty==11:words[oid[14]]=127<<8
  frames.append(render())
 else:frames.append(render())
 for j in {5:[12],11:[12,14],12:[]}[ty]:
  x=33+26*(j%4);variants=set();ref=render()
  for v in range(128):
   words[oid[j]]=v<<8
   p=render()
   assert all(abs(a-x)<=8 and 8<=b<=24 for a,b in p^ref)
   icon={(a-x,b-16) for a,b in p if abs(a-x)<=10 and 8<=b<=24}
   if j==12:
    h=(14*v+63)//127;top=(h+1)//2;low=-(h//2)
    want={(a,top) for a in range(-8,-4)}|{(a,low) for a in range(-5,1)}|{(a,0) for a in range(9)}|{(-8,b) for b in range(top+1)}|{(-5,b) for b in range(low,top+1)}|{(0,b) for b in range(low,1)}
    assert icon==want,(v,icon^want)
   else:
    assert (0,0) in icon and icon=={(-b,a) for a,b in icon}
    if v==0:assert len(icon)==1
    if v==127:assert len(icon)==33 and {(8,0),(6,6),(4,4)}<=icon
   variants.add(frozenset(icon))
   if v in (0,64,127):check_lock(j,p)
   count+=1
  assert len(variants)==(15 if j==12 else 9)
png('drum61',frames,2,4)
print('TYPE 12, CLK + SNAP',count,'PASS')
