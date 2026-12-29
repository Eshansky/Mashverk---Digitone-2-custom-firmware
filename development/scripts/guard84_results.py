"""Validate actual HW84 emulator runs and fill only identical decision histories."""
import csv,sys
from pathlib import Path
from guard84_trials import DIR,K,read,complete,path,batch
from hw21_weights import weights
from verify84 import SHA
from guard83_results import names
from guard83_trials import path as path83,DIR as OLD

CASES=[('6-serial',16,16),('6-tonal',14,16),('6-tonal',15,16),
       ('6-edge',11,16),('6-edge',12,16),('6-dense',10,24),('6-dense',11,24),
       ('7-move',14,24),('7-move',15,24),('7-move',16,24),
       ('7-dense',12,24),('7-dense',13,24),('7-dense',14,24)]
CONTROLS=[('custom',16,6),('kit-move',16,6),('load-roll',16,9),('8-pulse',16,6)]
assert __debug__

def validate(job,k):
 scene,n,nb=job
 f=path(*job,k)
 assert complete(f)
 assert f.read_text().splitlines()[0].split()[1:]==[SHA,scene,str(n),str(nb)],f
 a=read(f)
 assert len(a)==nb
 skips=0
 for i,r in enumerate(a):
  assert r['b']==i and r['peak_bps']==k and r['period']==666667
  assert r['cycles']<r['period'] and r['load']==round(r['cycles']/r['period']*100,3)
  assert len(r['raw_last'])==len(r['guard_trace'])==len(r['pcm'])==n
  assert not r.get('stock_nonfinite') and not r.get('stock_nonfinite_post')
  if job in CASES:
   assert r['types']==[int(scene[0])]*n and r['trigger']==(i in (1,5,9,13))
  for j,ty in enumerate(r['types']):
   assert r['weights'][j] in (0,weights[ty])
  assert {g[0] for g in r['guard_trace']}==set(range(n))
  inputs={s:(kind,seed,rec,change) for s,kind,seed,rec,change in r.get('peak_inputs',[]) if kind!=2}
  assert len(inputs)+len(r.get('pending_guard',[]))==n
  for raw,(slot,elapsed,last,peak,pred,left,miss) in zip(r['raw_last'],r['guard_trace']):
   assert last==raw*5//4 and pred==max(last,peak,12000)
   assert elapsed+left==r['limit'] and int(pred>left)==miss
   skips+=miss
   if slot in inputs:
    kind,seed,rec,change=inputs[slot]
    assert kind in (0,1) and change==kind*4000
    assert peak==max(seed*k//10000+change,rec)
  assert skips==r['skips']
  assert [g[0] for g in r['guard_trace'] if not g[-1]]==[v[0] for v in r['measured']]
  rest={s for s,c,flag in r['measured'] if flag}
  assert not rest.intersection(r['nonzero']) and all(r['weights'][s]==0 for s in rest)
  if i and not skips and scene!='load-roll':assert len(r['nonzero'])==n
 return a

def equivalent(a,k):
 # Only the branch differs for normal and fresh voices. A deferred change
 # may store a scaled seed for the next block and must run separately.
 if a[0]['peak_bps']==k:return True
 for r in a:
  if r.get('pending_guard') or any(p[1]==2 for p in r['peak_inputs']):return False
  for q,g in zip(r['peak_inputs'],r['guard_trace']):
   slot,kind,seed,rec,change=q
   assert g[0]==slot
   if (max(12000,g[2],seed*k//10000+change,rec)>g[5])!=bool(g[6]):
    return False
 return True

def compare(a,b):
 assert len(a)==len(b)
 for i,(r,s) in enumerate(zip(a,b)):
  for key in ('types','weights','trigger','cycles','pcm','nonzero','limit','measured','skips','raw_last'):
   assert r[key]==s[key],(key,i)
  assert [g[:3]+g[5:] for g in r['guard_trace']]==[g[:3]+g[5:] for g in s['guard_trace']],i

def stats(a):
 skip=a[-1]['skips']
 rest=sum(t[2] for r in a for t in r['measured'])
 peak=max(r['load'] for r in a)
 active=max(r['load'] for r in a[1:])
 zero=sum(len(r['types'])-len(r['nonzero']) for r in a[1:])
 trig=sum(g[-1] for r in a if r['trigger'] for g in r['guard_trace'])
 margin=min(r['limit']-r['last_end'] for r in a)
 spare=min(r['period']-r['cycles'] for r in a)
 return (skip,rest,skip+rest,trig,zero,peak,active,margin,spare)

def collect():
 results={};missing=[];comparisons=0
 for job in CASES:
  runs={k:validate(job,k) for k in K if complete(path(*job,k))}
  for k in K:
   choices=[v for v,a in runs.items() if equivalent(a,k)]
   if not choices:
    missing.append((*job,k)); continue
   src=min(choices,key=lambda v:abs(v-k))
   a=runs[src]
   for other in choices:
    if src!=other:
     compare(a,runs[other]);comparisons+=1
   if k==12500:
    # HW83 with only its last-cost multiplier changed in the emulator.
    refs=[path83(*job,f) for f in (12500,15000,10000) if complete(path83(*job,f))]
    ref=read(refs[0])
    assert all(max(12000,raw*5//4,g[3])>g[5] if g[-1] else max(12000,raw*5//4,g[3])<=g[5]
               for r in ref for raw,g in zip(r['raw_last'],r['guard_trace']))
    # R9 in a reference can be x1.5 or x1.0; compare the signal and
    # actual execution, independently of the raw prediction register.
    for r,s in zip(a,ref):
     for key in ('types','cycles','weights','measured','pcm','skips','limit','nonzero'):
      assert r[key]==s[key],(job,key,r['b'])
   results[(*job,k)]=(src,a,stats(a))
 return results,missing,comparisons

def export(name,head,lines):
 with (DIR/name).open('w',newline='',encoding='utf-8-sig') as file:
  w=csv.writer(file);w.writerow(head.split());w.writerows(lines)
def save(results):
 body=[];frames=[]
 for (scene,n,nb,k),(src,a,m) in results.items():
  body.append([scene,n,nb,k/10000,src/10000,*m])
  if k!=src:continue
  for r in a:
   skip=[g[0] for g in r['guard_trace'] if g[-1]]
   rest=[s for s,c,f in r['measured'] if f]
   frames.append([scene,n,k/10000,r['b'],int(r['trigger']),r['load'],r['period']-r['cycles'],r['limit']-r['last_end'],
                  len(skip),len(rest),' '.join(map(str,skip)),' '.join(map(str,rest))])
 export('results.csv','scene voices blocks peak_factor source_factor skip rest sum skip_on_trig zero_buffers peak_load_pct active_peak_pct min_internal_spare min_frame_spare',body)
 export('blocks.csv','scene voices peak_factor block trig load_pct spare_to_end spare_to_limit skips rest skipped_slots resting_slots',frames)
 return sum(row[3]==row[4] for row in body),len(frames)
if __name__=='__main__':
 results,missing,checks=collect()
 for job in CASES:
  print(*job,' '.join('%d/%d'%results[(*job,k)][2][:2] if (*job,k) in results else '-' for k in K))
 print('Missing',missing)
 if missing and '--fill' in sys.argv:
  batch(missing,5)
  results,missing,checks=collect()
 if not missing:
  print('Verified, direct runs and blocks',save(results),'equal history cross-checks',checks)
 elif '--partial' not in sys.argv:raise SystemExit(1)
