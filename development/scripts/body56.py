from pathlib import Path
exec(Path('scripts/drum56_pixels.py').read_text().split('pairs=')[0])
page=0
rows=[]
pages=[]
for ty in (14,5,11,12):
 set_drum(ty)
 default=render();pages.append(default)
 locked=[oid[7]];inv=render();locked=[]
 assert inv^default=={(111+dx,dy) for dx in range(-11,12) for dy in range(26)}
 frame=set();states=set()
 for i,v in enumerate([0,24,48,81,104,127]):
  words[oid[7]]=v<<8
  p=render()
  assert not any(abs(x-111)>10 or not 8<=y<=24 for x,y in p^default)
  sprite=frozenset((x-111,y-16) for x,y in p if abs(x-111)<=10 and 8<=y<=24)
  states.add(sprite)
  for a,b in sprite:frame.add((10+21*i+a,26+b))
 print(ty,len(states))
 assert len(states)==6
 rows.append(frame)
png('body56',pages,2,4)
png('sprites56',[{(x,y+(9 if n%2==0 else -10)) for n in (k,k+1) for x,y in rows[n]} for k in (0,2)],1,6)
print('BODY locks and levels PASS')
# Render the comparison legend with the device's own fonts.
def legend(text,x,y):
 u.mem_write(c+32,bytes(1024))
 u.mem_write(0x8006a000,b'%s\0')
 u.mem_write(0x8006a100,text.encode()+b'\0')
 call(0x40115668,c,0x40291760 if len(text)<=4 else 0x40293c64,x,y,1,0,0,0x8006a000,0x8006a100)
 data=u.mem_read(c+32,1024)
 return {(i//8,i%8*8+b) for i,a in enumerate(data) if a for b in range(8) if a&(128>>b)}
pairs=[]
for index,(ty,name) in enumerate([(14,'KICK'),(5,'PERC'),(11,'SNARE'),(12,'METAL')]):
 if index%2==0:pairs.append(set())
 set_drum(ty)
 y=39-25*(index%2)
 pairs[-1].update(legend(name,14,y-3))
 for i,v in enumerate([0,48,100,127]):
  words[oid[7]]=v<<8
  sprite=render()
  pairs[-1].update((a-111+41+24*i,b-16+y) for a,b in sprite if abs(a-111)<=10 and 8<=b<=24)
png('levels56',pairs,1,5)
