from pathlib import Path
exec(Path('scripts/drum56_pixels.py').read_text().split('pairs=')[0])
set_drum(11);page=1
frames=[]
for j in [12,14]:
 row=set()
 for i,v in enumerate([0,32,64,96,127]):
  words[oid[j]]=v<<8
  x=33+26*(j%4)
  for a,b in render():
   if abs(a-x)<=11 and b<26:row.add((12+26*i+a-x,b+(27 if j==12 else 0)))
 frames.append(row)
png('levels61',[frames[0]|frames[1]],1,5)
