"""HW85, reserve in thousandths of a percent in the emulator only. The previous cost always stays at 5/4."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,sys,subprocess
DIR=Path('../benchmarks/guard85')
K=(12500,11250,10000,9375,8750,7500,6250)
SUITE="""
6-dense:10:24:12500 6-dense:11:24:10000,6250 6-dense:12:24:6250,7500 6-dense:13:2:6250
6-edge:11:16:12500 6-edge:12:16:6250 6-edge:13:16:6250 6-edge:14:2:6250
6-serial:16:16:12500 6-tonal:14:16:12500 6-tonal:15:16:11250,12500,6250
6-tonal:16:16:10000,6250,9375 6-tonal:16:32:8750
7-dense:12:24:12500 7-dense:13:24:10000,11250,12500,9375 7-dense:14:24:6250,8750,9375
7-dense:15:24:6250 7-dense:16:2:6250 7-move:15:24:12500
7-move:16:24:10000,11250,12500,6250 7-move:16:48:10000
8-pulse:16:6:12500 custom:16:6:12500 kit-move:16:6:12500 load-roll:16:9:12500
""".split()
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
  p=subprocess.run([sys.executable,'-u','scripts/poly82.py','85',scene,str(n),str(blocks),'--reserve',str(k)],stdout=fd,stderr=subprocess.STDOUT)
 if p.returncode:
  print(f,f.read_text()[-450:],flush=True)
  raise RuntimeError(f)
 a=read(f)
 assert len(a)==blocks and all(y['reserve']==k for y in a)
 print(f.name,'SKIP',a[-1]['skips'],'rest',sum(z[2] for y in a for z in y['measured']),'peak',max(y['load'] for y in a),'headroom',min(y['limit']-y['last_end'] for y in a),flush=True)
def batch(jobs,pool):
 (DIR/'logs').mkdir(parents=True,exist_ok=True)
 assert len(set(jobs))==len(jobs)
 with ThreadPoolExecutor(pool) as t:
  list(t.map(run,jobs))
if __name__=='__main__':
 jobs=[]
 for spec in (SUITE if sys.argv[2:]==['--suite'] else sys.argv[2:]):
  scene,n,blocks,factors=spec.split(':')
  for k in K if factors=='all' else map(int,factors.split(',')):
   jobs.append((scene,int(n),int(blocks),k))
 assert jobs and all(job[-1] in K for job in jobs)
 batch(jobs,int(sys.argv[1]))
