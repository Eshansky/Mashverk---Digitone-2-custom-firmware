from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=6
init(t);frames=[]
for page in range(1,5):
 words[oid[8*page+1]]=raw(8*page+1,127)
 words[oid[8*page]]=raw(8*page,page%2)
 frames.append(render())
png('ratios',frames,2,4)
