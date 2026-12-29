"""Reconcile host counters with actual DSP dispatch. Validate boot evidence for this image."""
import csv, gzip, hashlib, re, statistics, sys
from pathlib import Path
import candidate122 as fw
d=Path(__file__).resolve().parent
def log(name):
    s=(d/(name+'.log')).read_text()
    assert not any(word in s for word in ['Traceback','AssertionError','[FAIL]']),name
    return s
sha=lambda buf:hashlib.sha256(buf).hexdigest()
digest=sha(fw.syx.read_bytes())
assert __debug__ and digest in log('pack') and 'integrity and signature  (21/21)' in log('pack')
assert digest in log('dsp') and sha(fw.dsp) in log('dsp')
assert 'SHARC boot from packed candidate PASS' in log('dsp')
assert gzip.decompress((d/'final.snap.gz').read_bytes())==gzip.decompress((d/'pack.snap.gz').read_bytes())
assert 'kernel 0x200ceca2 7320 6430 slack 890' in log('patch')
cases=log('compare').splitlines()
motions=log('test_motion').splitlines()
assert len(cases)==10 and all('bit exact' in s for s in cases)
assert len(motions)==12 and all(s.startswith('exact') for s in motions)
assert all(min(map(float,s.split()[4:6]))>0 for s in motions)
assert 'FLTs 128' in motions[0]
assert '1024 bit exact stereo' in log('combo')
n=sum(int(s.split()[4]) for s in cases)+sum(int(s.split()[2]) for s in motions)+1024
assert n==4480
assert 'ATLAS bit exact 12/12' in log('atlas')
with (d/'atlas.csv').open() as file: atlas=list(csv.DictReader(file))
assert len(atlas)==12 and len({r['sound'] for r in atlas})==12
assert all(int(r['blocks'])==224 and float(r['saved_pct'])>0 and float(r['peak'])>0 for r in atlas)
n+=sum(int(r['blocks']) for r in atlas)
assert n==7168
print(f'PASS {n} matched stereo and multitrack blocks')
def calculate(rows,k,f,label):
    assert all(int(r['op4'])==k and int(r['disp'])==f for r in rows)
    assert [int(row['block']) for row in rows]==list(range(len(rows)))
    assert all(16-int(row['synth_calls'])==int(row['missing_mask'],16).bit_count() for row in rows)
    c=[int(row['cycles']) for row in rows]
    missed=sum(16-int(row['synth_calls']) for row in rows)
    guard=sum(int(row['guard_skips']) for row in rows)
    assert max(c)<666667
    if label==122:assert missed==guard==0
    print(label,k,f,rows[0]['mode'],len(c),f'mean {statistics.mean(c[32:])/6666.67:.3f} peak {max(c)/6666.67:.3f} guard {guard} absent {missed}')
    return c
for k in (9,10,12):
    for f in (1,0):
        stem=f'dispatch-{k}-{f}'
        log(stem)
        with (d/(stem+'.csv')).open() as file: data=list(csv.DictReader(file))
        for v,label in [('ui121',121),(d.name,122)]:
            rows=[r for r in data if r['version']==v and r['mode']=='lanes']
            assert len(rows)==1152
            costs=calculate(rows,k,f,label)
            # A separate timed run sampled the render-exit PC rather than the voice entry.
            with (d/f'{v}-{16 if k==9 else 17}-{k}-{f}.csv').open() as file:
                ref=[int(r[0]) for r in csv.reader(file) if not r[0].startswith('#')]
            assert costs[:len(ref)]==ref and len(ref)==(256 if k==12 else 1152)
        if k==12 and not f:
            rows=[r for r in data if r['mode']=='chord']
            assert len(rows)==320
            calculate(rows,k,f,122)
if '--quick' in sys.argv:sys.exit(0)
with (d/'dispatch-12-1-8192.csv').open() as file: rows=list(csv.DictReader(file))
assert len(rows)==8192 and all(r['version']==d.name for r in rows)
calculate(rows,12,1,122)
assert 'missed 0 active 16' in log('dispatch-12-1-8192')
for seed in ('zero','122'):
    s=log('cold-'+seed)
    assert 'UI boot PASS' in s and '450000000' in s and 'TWIN installed, cold BSS empty' in s
    assert digest in s
assert digest in log('automatic') and '128 SHARC full frames PASS' in log('automatic')
assert (d/'app-frames.bin').read_bytes()==(d.parent/'ui121/app-frames.bin').read_bytes()
print('HW122 validated',digest)
