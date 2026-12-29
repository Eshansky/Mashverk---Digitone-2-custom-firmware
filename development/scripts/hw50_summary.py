from pathlib import Path
import json
p=Path('../builds/HW50/checks')
def rows(name):return [json.loads(l) for l in (p/(name+'.log')).read_text().splitlines() if l.startswith('{')]
def hashes(name):return [l.split()[1:] for l in (p/(name+'.hash')).read_text().splitlines()]
if __name__=='__main__':
 for k in [0,1,2,3,*range(5,14),'mixed','swap']:
  a='ref-'+str(k);b='new-'+str(k)
  if not (p/(b+'.hash')).exists():continue
  x,y=rows(a),rows(b)
  if not x or not y:continue
  print(k,len(y),*[max(r['load'] for r in d) for d in (x,y)],'skips',y[-1]['skips'],'audio',max(x[-1]['raw']),'diff',[(r['b'],[i for i in range(len(h)) if h[i]!=j[i] and i!=20],r['dry']==s['dry'],r['pcm']==s['pcm']) for r,s,h,j in zip(x,y,hashes(a),hashes(b)) if (h[:20]!=j[:20] or h[21:]!=j[21:] or r['dry']!=s['dry'] or r['pcm']!=s['pcm'])][:1])
