from pathlib import Path
import json,sys
p=Path('../benchmarks/ep50')
def rows(t):return [json.loads(l) for l in (p/(t+'.log')).read_text().splitlines() if l.startswith('{')]
def hashes(t):return [l.split()[1:] for l in (p/(t+'.hash')).read_text().splitlines()]
a=sys.argv[1]
for t in sys.argv[2:]:
 print(t)
 if not (p/(t+'.hash')).exists():continue
 for r,s,i,j in zip(rows(a),rows(t),hashes(a),hashes(t)):
  print(s['b'],s['load'],s['DDR'],sum(s['voice']),s['dry']==r['dry'],s['pcm']==r['pcm'],[n for n,(x,y) in enumerate(zip(i,j)) if x!=y])
