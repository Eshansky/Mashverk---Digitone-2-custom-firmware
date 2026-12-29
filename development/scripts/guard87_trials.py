"""HW87 DSP. GR_LIMIT is only read by ColdFire. No changes inside the DSP emulator."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,sys,subprocess
DIR=Path('../benchmarks/guard87')
SUITE="""
7-move:16:24 7-dense:13,14,16:24
6-tonal:15,16:16 6-serial:16:16 6-edge:11,12:16 6-dense:11,12:24
pair4-play:16:16 pair8-play:16:16 pair12-play:16:16 back-play:16:16
pair8-dense:16:16 back-matched:16:16
6-dense:13,14,16:6 6-init:16:16 7-init:16:16 6-late:14,16:16
custom:16:6 kit-move:16:6 8-pulse:16:6 load-roll:16:9
6-dense_start:14,16:6 pair8-dense_start:16:6 7-move_start:16:8
7-dense_start:16:6 6-init_start:16:6 exact-play:16:16
7-move_start:15:8 7-dense_start:13:6 6-dense_start:11:6 exact-play_start:16:8
""".split()
def path(scene,n,blocks):
 return DIR/'logs'/f'{scene}-{n}-{blocks}.log'
def read(p):
 return [json.loads(x) for x in p.read_text().splitlines() if x.startswith('{')]
def complete(f):
 return f.exists() and f.read_text().endswith('DONE\n')
def run(job):
 f=path(*job)
 if complete(f):return
 scene,n,blocks=job
 with f.open('w') as fd:
  p=subprocess.run([sys.executable,'-u','scripts/poly82.py','87',scene,str(n),str(blocks)],stdout=fd,stderr=subprocess.STDOUT)
 if p.returncode:
  print(f,f.read_text()[-450:],flush=True)
  raise RuntimeError(f)
 a=read(f)
 assert len(a)==blocks and all(y['reserve']==10000 and y['peak_bps']==11250 for y in a)
 print(f.name,'SKIP',a[-1]['skips'],'rest',sum(z[2] for y in a for z in y['measured']),'peak',max(y['load'] for y in a),'headroom',min(y['limit']-y['last_end'] for y in a),flush=True)
def batch(jobs,pool):
 (DIR/'logs').mkdir(parents=True,exist_ok=True)
 assert len(set(jobs))==len(jobs)
 with ThreadPoolExecutor(pool) as t:
  list(t.map(run,jobs))

def expand(specs):
 return [(scene,int(n),int(b)) for spec in specs for scene,ns,b in [spec.split(':')] for n in ns.split(',')]
if __name__=='__main__':
 batch(expand(SUITE if sys.argv[2:]==['--suite'] else sys.argv[2:]),int(sys.argv[1]))
