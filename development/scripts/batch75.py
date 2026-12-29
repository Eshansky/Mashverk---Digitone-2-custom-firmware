"""Schedule full SHARC blocks, preserving the logs of each test."""
from pathlib import Path
import concurrent.futures,subprocess,sys
rev=sys.argv[1]
out=Path(f'../builds/HW{rev}/checks')
def run(arg):
 scene,n,nb=arg.split(':')
 path=out/f'{rev}-{scene}-{n}.log'
 with path.open('w') as f:
  x=subprocess.run([sys.executable,'-u','scripts/poly75.py',rev,scene,n,nb],stdout=f,stderr=subprocess.STDOUT)
 print(path.name,x.returncode,flush=True)
 if x.returncode:print(path.read_text()[-400:],flush=True)
 return x.returncode
with concurrent.futures.ThreadPoolExecutor(int(sys.argv[2])) as pool:
 failed=sum(list(pool.map(run,sys.argv[3:])))
sys.exit(int(failed>0))
