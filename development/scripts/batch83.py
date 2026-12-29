"""Reproduce the published HW82 tests on HW83, plus fresh paired slot swaps."""
from pathlib import Path
import concurrent.futures, hashlib, subprocess, sys

root=Path('../builds')
out=root/'HW83/checks'
digest={r:hashlib.sha256((root/f'OP4-HW{r}-candidate.syx').read_bytes()).hexdigest() for r in (82,83)}
def matrix():
    runs=[]
    for path in sorted((root/'HW82/checks').glob('82-*.log')):
        first=path.read_text().splitlines()[0].split()
        assert first[1]==digest[82] and len(first)==5
        runs.append((83,first[2],int(first[3]),int(first[4])))
    assert len(set(runs))==32
    runs.sort(key=lambda t: ('move' not in t[1] and 'dense' not in t[1],t[1][0] not in '67'))
    runs += [(r,scene,n,12) for scene,n in [('7-switch',15),('9-switch',16)] for r in (82,83)]
    return runs

def extended():
    return [(v,scene,n,24) for scene,n in [('7-move',15),('7-move',14),('7-dense',12),('6-dense',10)]
            for v in (82,83)]

def simulate(job):
    rev,scene,n,nb=job
    path=out/f'{rev}-{scene}-{n}.log'
    if path.exists():
        lines=path.read_text().splitlines()
        if lines and lines[-1]=='DONE' and lines[0].split()[1:]==[digest[rev],scene,str(n),str(nb)]:
            return 0
    with path.open('w') as f:
        p=subprocess.run([sys.executable,'-u','scripts/poly82.py',str(rev),scene,str(n),str(nb),'--guard-trace'],stdout=f,stderr=subprocess.STDOUT)
    print(path.name,p.returncode,flush=True)
    if p.returncode: print(path.read_text()[-450:],flush=True)
    return int(bool(p.returncode))

if __name__=='__main__':
    jobs=matrix()
    if '--long' in sys.argv:
        jobs=extended()
        out=out/'long'
        out.mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(int(sys.argv[1])) as pool:
        sys.exit(int(any(list(pool.map(simulate,jobs)))))
