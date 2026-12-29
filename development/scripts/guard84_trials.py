"""HW84, peak margin in the emulator only. The previous cost always stays at 5/4."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,sys,subprocess
DIR=Path('../benchmarks/guard84')
K=(12500,11875,11250,10625,10000)
def path(scene,n,blocks,k):
 return DIR/'logs'/f'{scene}-{n}-{blocks}-{k}.log'
def read(p):
 return [json.loads(x) for x in p.read_text().splitlines() if x.startswith('{')]
def complete(f):
 return f.exists() and f.read_text().endswith('DONE\n')
def run(job):
 f=path(*job)
 if complete(f):return
 scene,n,blocks,k=job
 with f.open('w') as fd:
  p=subprocess.run([sys.executable,'-u','scripts/poly82.py','84',scene,str(n),str(blocks),'--peak-bps',str(k)],stdout=fd,stderr=subprocess.STDOUT)
 if p.returncode:
  print(f,f.read_text()[-450:],flush=True)
  raise RuntimeError(f)
 a=read(f)
 assert len(a)==blocks and all(y['peak_bps']==k for y in a)
 print(f.name,'SKIP',a[-1]['skips'],'rest',sum(z[2] for y in a for z in y['measured']),'peak',max(y['load'] for y in a),'headroom',min(y['limit']-y['last_end'] for y in a),flush=True)
def batch(jobs,pool):
 (DIR/'logs').mkdir(parents=True,exist_ok=True)
 assert len(set(jobs))==len(jobs)
 with ThreadPoolExecutor(pool) as t:
  list(t.map(run,jobs))
if __name__=='__main__':
 jobs=[]
 for spec in sys.argv[2:]:
  scene,n,blocks,factors=spec.split(':')
  for k in K if factors=='all' else map(int,factors.split(',')):
   jobs.append((scene,int(n),int(blocks),k))
 batch(jobs,int(sys.argv[1]))
