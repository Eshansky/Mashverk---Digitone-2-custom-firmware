from pathlib import Path
import json,hashlib
outdir=Path(__file__).parent
exec(Path('scripts/drum56_pixels.py').read_text().split('pairs=')[0])
assert Path('../builds/OP4-HW56-candidate.syx').read_bytes()==Path('../builds/HW56/DN2-HW56-OS1.11.syx').read_bytes()
result=[]
for t,name,page,j,i in [(14,'KICK',0,7,7),(5,'PERC',0,7,7),(11,'SNARE',0,7,7),(12,'METAL',0,7,7),(6,'OP-4',0,5,5),(7,'WAVE',1,10,2),(8,'CHIP',2,22,6),(9,'CZ PHASE',0,6,6),(10,'WEST',0,5,5),(13,'EP-73',1,14,6)]:
 if t in dr.types:
  set_drum(t)
  raw={13:dr.epraw,14:dr.kickraw}.get(t,dr.raw)
 else:init(t)
 cx=33+26*(i%4);cy=16+27*(i<4)
 frames=[];base=None
 for v in range(121 if t==9 else 128):
  words[oid[j]]=raw(j,v)
  p=render()
  crop={(a,b) for a,b in p if abs(a-cx)<=10 and abs(b-cy)<=8}
  if base is None:base=p-crop
  frames.append(sorted([a-cx+10+(cy+8-b)*21 for a,b in crop]))
 result.append(dict(name=name,page=page+1,knob='ABCDEFGH'[i],x=cx,y=53-cy,base=sorted([a+(53-b)*128 for a,b in base]),old=frames))
 print(name,len(base),len({tuple(f) for f in frames}),flush=True)
(outdir/'base.json').write_text(json.dumps(result))
(outdir/'legend.py').write_text('def legend'+Path('scripts/body56.py').read_text().split('def legend')[1].split('pairs=[]')[0])
exec((outdir/'legend.py').read_text())
(outdir/'font.json').write_text(json.dumps({k:[(a-64,10-b) for a,b in legend(k,64,10)] for k in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-+.'}))
