"""Validate outcomes with the same memory clock and no firmware writes.
A shared trace is eligible only up to the first DIFFERENT branch. If a
decision changes anywhere we require another SHARC run with that decision.
"""
from guard83_trials import K,DIR,REF,SHA,read,path,batch
from hw21_weights import weights
from pathlib import Path
import csv,hashlib,sys
assert __debug__
cases=[
 ('6-dense',10,24),('6-dense',11,24),
 ('7-dense',12,24),('7-dense',13,24),('7-dense',14,24),
 ('7-move',14,24),('7-move',15,24),('7-move',16,24),
 ('6-serial',16,16),('6-tonal',14,16),('6-tonal',15,16),
 ('6-burst',11,16),('6-edge',10,16),('6-edge',11,16),('6-edge',12,16)]
names={'6-dense':'OP-4, четыре шума','6-serial':'OP-4, синусы','6-tonal':'OP-4, четыре формы',
       '6-burst':'OP-4, синус + три шума','6-edge':'OP-4, полусинус + три шума',
       '7-dense':'WAVE, стресс','7-move':'WAVE, движение'}
def same_history(a,b):
 # Ignore the two intermediate predictions and compare all decisions,
 # signal hashes, costs, state indicators and frame timing.
 assert len(a)==len(b)
 for x,y in zip(a,b):
  for key in ('types','pcm','measured','trigger','nonzero','limit','cycles','skips','weights','load'):
   assert x[key]==y[key],(key,x['b'])
  assert [r[:2]+[r[3]]+r[5:] for r in x['guard_trace']]==[r[:2]+[r[3]]+r[5:] for r in y['guard_trace']]
def validate(job,k):
 scene,n,blocks=job
 file=path(*job,k)
 text=file.read_text().splitlines()
 assert text[0].split()[1:]==[SHA,scene,str(n),str(blocks)] and text[-1]=='DONE',file
 a=read(file)
 assert len(a)==blocks
 count=0
 for i,r in enumerate(a):
  assert r['b']==i and r['last_bps']==k and r['period']==666667
  assert r['types']==[int(scene[0])]*n and r['trigger']==(i in (1,5,9,13))
  assert len(r['raw_last'])==len(r['guard_trace'])==n
  assert len(r['pcm'])==n and not r.get('stock_nonfinite') and not r.get('stock_nonfinite_post')
  assert set(g[0] for g in r['guard_trace'])==set(range(n))
  assert r['cycles']<r['period'] and r['load']==round(r['cycles']/r['period']*100,3)
  for raw,(slot,elapsed,last,peak,pred,left,skip) in zip(r['raw_last'],r['guard_trace']):
   assert last==raw*k//10000 and pred==max(last,peak,12000)
   assert elapsed+left==r['limit'] and skip==int(pred>left)
   count+=skip
  assert count==r['skips']
  assert [g[0] for g in r['guard_trace'] if not g[-1]]==[v[0] for v in r['measured']]
  rest={i for i,c,s in r['measured'] if s}
  assert not rest.intersection(r['nonzero'])
  assert all(w in (0,weights[int(scene[0])]) for w in r['weights'])
  assert all(r['weights'][j]==0 for j in rest)
  if i and not count:assert len(r['nonzero'])==n
 return a

def follows(a,k):
 # Raw cost is an integer from GUARD.COST_PERC. Once max() is evaluated
 # the only live output of this test is the GT branch (both paths
 # overwrite the scratch registers). Do not carry a divergent run on.
 return all((max(raw*k//10000,g[3],12000)>g[5])==bool(g[6])
            for r in a for raw,g in zip(r['raw_last'],r['guard_trace']))
def metrics(a,k):
 skips=a[-1]['skips']
 rest=sum(v[2] for r in a for v in r['measured'])
 silent=sum(len(r['types'])-len(r['nonzero']) for r in a[1:])
 full=sum(len(r['types'])==sum(1 for i,c,s in r['measured'] if s==0) for r in a[1:])
 launch=sum(g[6] for r in a if r['trigger'] for g in r['guard_trace'])
 end=min(r['limit']-r['last_end'] for r in a)
 active=max(r['load'] for r in a[1:])
 worst=max(r['load'] for r in a)
 room=min(r['period']-r['cycles'] for r in a)
 margin=min(g[5]-max(g[3],12000,raw*k//10000) for r in a
            for raw,g in zip(r['raw_last'],r['guard_trace']) if not g[-1])
 return (skips,rest,skips+rest,launch,silent,full,worst,active,end,room,margin)

def collect():
 runs={};missing=[];matches=0
 for job in cases:
  scene,n,blocks=job
  direct={}
  for k in K:
   f=path(*job,k)
   if f.exists() and f.read_text().endswith('DONE\n'):
    direct[k]=validate(job,k)
  if not direct:
   missing.append((*job,15000))
   continue
  for k in K:
   choices=[v for v,a in direct.items() if follows(a,k)]
   if not choices:
    missing.append((*job,k));continue
   source=k if k in direct else min(choices,key=lambda v:abs(v-k))
   a=direct[source]
   for other in choices:
    if other!=source:
     same_history(a,direct[other])
     matches+=1
   runs[(*job,k)]=(source,a,metrics(a,k))
   if k==15000:
    for root in (REF,REF/'long'):
     ref=root/f'83-{scene}-{n}.log'
     if ref.is_file():
      ctrl=read(ref)
      assert len(ctrl)<=len(a)
      same_history(a[:len(ctrl)],ctrl)
 return runs,missing,matches

def save(file,header,rows):
 with (DIR/file).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(rows)

def summary(runs):
 table=[];perblock=[]
 for (scene,n,blocks,k),(source,a,m) in runs.items():
  table.append([scene,n,blocks,k/10000,source/10000,*m])
  if k==source:
   for row in a:
    gaps=[g[0] for g in row['guard_trace'] if g[-1]]
    rests=[t for t,c,r in row['measured'] if r]
    perblock.append([scene,n,k/10000,row['b'],int(row['trigger']),row['load'],row['cycles'],
                     row['period']-row['cycles'],row['limit']-row['last_end'],len(gaps),len(rests),
                     len(row['nonzero']),' '.join(map(str,gaps)),' '.join(map(str,rests))])
 save('results.csv','scene voices blocks factor source_factor skips rest total_not_rendered skips_on_trigger zero_buffers_after_start full_blocks_after_start peak_pct active_peak_pct min_limit_minus_last_voice_end min_frame_spare min_admission_slack',table)
 save('blocks.csv','scene voices factor block trigger load_pct cycles spare limit_minus_last_end skips rest nonzero_buffers skipped_slots resting_slots',perblock)
 return sum(1 for r in table if r[3]==r[4]),len(perblock)
def unchanged():
 for s in (DIR/'before.sha256').read_text().splitlines():
  sha,name=s.split('  ',1)
  assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha,name
 assert hashlib.sha256((REF.parent/'DN2-HW83-OS1.11.syx').read_bytes()).hexdigest()==SHA

if __name__=='__main__':
 unchanged()
 results,missing,matches=collect()
 for job in cases:
  print(*job,' '.join('%d/%d'%results[(*job,k)][2][:2] if (*job,k) in results else '-' for k in K))
 print('Missing',missing)
 if missing and '--fill' in sys.argv:
  batch(missing,4)
  results,missing,matches=collect()
 if not missing:
  print('Verified, direct runs and blocks',summary(results),'matching comparisons',matches)
 elif '--partial' not in sys.argv:raise SystemExit(1)
