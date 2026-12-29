from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=10;init(t)
def pages():
 global page
 frames=[]
 for page in [2,3]:
  frames.append(render())
 return frames
base=pages()
for j,v in enumerate([24,66,100,3,8,1,12,72,80,55,64,4,91,1,13,72],16):words[oid[j]]=raw(j,v)
png('WEST46',pages(),2,5)
png('Default',base,2,5)
