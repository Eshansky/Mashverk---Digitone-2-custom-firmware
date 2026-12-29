"""Verify the assembled HW6 against the first (no table cache) run."""
import json,hashlib,statistics,sys
from pathlib import Path
out=Path('../benchmarks/op4')
for key in sys.argv[1:]:
 def rows(folder):return json.loads((folder/('startup-'+key+'.json')).read_text())
 current=rows(out)
 reference=rows(out/'hw6/first')
 assert len(current)==8
 n=current[0]['n']
 for r,b in zip(current,reference):
  assert r['skips']==0 and r['load']<100 and not set(r['bad_raw']).intersection(range(n)),r['b']
  if r['b']:
   assert min(r['raw'][:n])>0 and len(set(r['pcm'][:n]))==n
   for i in range(n):
    if not any(i in prev['skipped'] for prev in reference[:r['b']+1]):
     assert r['pcm'][i]==b['pcm'][i],(key,r['b'],i)
 print(key,'attack',current[1]['load'],'held',round(statistics.mean(b['load'] for b in current[2:-1]),2),'peak with notes',max(b['load'] for b in current[1:]),'skips',current[-1]['skips'],'invalid raw slots',sorted(set(i for b in current for i in b['bad_raw'])))
