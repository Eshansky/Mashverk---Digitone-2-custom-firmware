from pathlib import Path
import json
p=Path('../builds/HW51/checks')
def rows(name):return [json.loads(l) for l in (p/(name+'.log')).read_text().splitlines() if l.startswith('{')]
def hashes(name):return [l.split()[1:] for l in (p/(name+'.hash')).read_text().splitlines()]
if __name__=='__main__':
 for f in p.glob('ref-*.hash'):
  a=f.stem;b=a.replace('ref','new')
  if not (p/(b+'.hash')).exists():continue
  x,y=rows(a),rows(b)
  print(a,len(x),len(y),[max(r['load'] for r in d) if d else 0 for d in (x,y)],[d[-1]['skips'] if d else 0 for d in (x,y)],[(r['b'],[i for i in range(len(h)) if h[i]!=j[i] and i!=20],r['dry']==s['dry'],r['pcm']==s['pcm']) for r,s,h,j in zip(x,y,hashes(a),hashes(b)) if (h[:20]!=j[:20] or h[21:]!=j[21:] or r['dry']!=s['dry'] or r['pcm']!=s['pcm'])][:1])
