"""One row per run. A skip is one voice omitted for one block, not a dropped note."""
from pathlib import Path
import json,sys,statistics
root=Path('../benchmarks/op4')
def stats(rows):
 first=next(r for r in rows if r['trigger'])
 n,md,fm=first['n'],first['md'],first['fm']
 groups=[range(n),range(n,n+md),range(n+md,n+md+fm)]
 before=rows[:first['b']]
 playing=rows[first['b']:]
 def describe(blocks):
  return dict(blocks=len(blocks),peak=round(max(b['load'] for b in blocks),2),overruns=sum(b['cycles']>666667 for b in blocks),skips=[sum(t in g for b in blocks for t in b['skipped']) for g in groups])
 assert sum(sum(describe(blocks)['skips']) for blocks in [before,playing])==rows[-1]['skips']
 return dict(voices=[n,md,fm],setup=describe(before),attack_skip=first['skipped'],playing=describe(playing),mean=round(statistics.mean(b['load'] for b in playing),2),invalid=sorted(set(t for b in playing for t in b.get('bad_raw',[]))),active_op4=[sum((b['raw'][t] or 0)>0 for t in groups[0]) for b in playing])
for key in sys.argv[1:]:
 rr=json.loads((root/('startup-'+key+'.json')).read_text())
 print(key,json.dumps(stats(rr)))
