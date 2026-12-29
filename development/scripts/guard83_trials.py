"""Only for the SHARC runner. Never builds, loads to a device or changes a .syx."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,json
DIR=Path('../benchmarks/guard83')
REF=Path('../builds/HW83/checks')
SHA='28eea8b36c4fe322d13cc8b58692fa66a216333c414652d67a6ca52790ad08a5'
K=(15000,13750,13125,12500,11250,10000)
def path(scene,n,blocks,k):
 return DIR/'logs'/f'{scene}-{n}-{blocks}-{k}.log'
def read(p):
 return [json.loads(x) for x in p.read_text().splitlines() if x.startswith('{')]
def run(job):
 scene,n,blocks,k=job
 f=path(*job)
 if f.exists() and f.read_text().endswith('DONE\n'):
  return
 with f.open('w') as fd:
  p=subprocess.run([sys.executable,'-u','scripts/poly82.py','83',scene,str(n),str(blocks),'--last-bps',str(k)],stdout=fd,stderr=subprocess.STDOUT)
 if p.returncode:
  print(f,f.read_text()[-450:],flush=True)
  raise RuntimeError(f)
 a=read(f)
 assert len(a)==blocks and all(y['last_bps']==k for y in a)
 print(f.name,'SKIP',a[-1]['skips'],'rest',sum(z[2] for y in a for z in y['measured']),'peak',max(y['load'] for y in a),flush=True)
def batch(jobs,pool):
 (DIR/'logs').mkdir(parents=True,exist_ok=True)
 with ThreadPoolExecutor(pool) as t:
  list(t.map(run,jobs))
if __name__=='__main__':
 pool=int(sys.argv[1])
 jobs=[]
 for spec in sys.argv[2:]:
  scene,n,blocks,factors=spec.split(':')
  for k in K if factors=='all' else map(int,factors.split(',')):
   jobs.append((scene,int(n),int(blocks),k))
 assert len(set(jobs))==len(jobs)
 batch(jobs,pool)
