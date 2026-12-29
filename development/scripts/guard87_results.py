"""Validate the actual HW87 traces and compare matched HW86 runs."""
import csv,sys
from guard87_trials import DIR,SUITE,expand,path,read,complete
from guard86_trials import path as path86, SUITE as ORIGINAL
from guard85_results import P,limit as measured_limit
from selector86 import total
from hw21_weights import weights
from verify87 import SHA
assert __debug__
JOBS=expand(SUITE)
def csvfile(name,header,rows):
 with (DIR/name).open('w',encoding='utf-8-sig',newline='') as fd:
  w=csv.writer(fd);w.writerow(header);w.writerows(rows)

def limit(r,k):
 if not r['tail_clock']:return min(288000,P-P//10-312000)
 return measured_limit(r,k)

CONTROLS=['custom','kit-move','8-pulse','load-roll']
def ids(scene,n):
 name=scene.split('-')[0]
 if name.isdigit():return [int(name)]*n
 if name.startswith('pair'):
  ops=int(name[4:])
  return [6]*ops+[7]*(16-ops)
 if name=='exact':return [14,12,11,9]+[7]*3+[6]*9
 if name=='back':return [7]*8+[6]*8
 if name=='custom':return [5,6,7,8,9,10,11,12,13,14,8,8,9,9,10,10]
 if name=='kit':return [7]*12+[14,11,12,13]
 if name=='load':return [6,7,8,9,10,13,5,11,12,14,6,7,8,9,10,13]
 raise ValueError(scene)

def validate(job):
 k=10000
 scene,n,nb=job
 f=path(*job)
 assert complete(f),f
 assert f.read_text().splitlines()[0].split()[1:]==[SHA,scene,str(n),str(nb)],f
 a=read(f)
 assert len(a)==nb
 skips=0
 for i,r in enumerate(a):
  assert r['b']==i and r['peak_bps']==11250 and r['period']==P and r['reserve']==k
  assert bool(r['tail_clock'])==bool(i),(job,i,r['tail_clock'])
  assert r['limit']==limit(r,k) and r['load']==round(r['cycles']/P*100,3)
  assert len(r['raw_last'])==len(r['guard_trace'])==len(r['pcm'])==n
  assert not r.get('stock_nonfinite') and not r.get('stock_nonfinite_post')
  assert r['types']==ids(scene,n)
  if scene!='load-roll':assert r['trigger']==(i in ((0,4,8,12) if scene.endswith('_start') else (1,5,9,13)))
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
    assert peak==max(seed*9//8+change,rec)
  assert skips==r['skips']
  assert [g[0] for g in r['guard_trace'] if not g[-1]]==[v[0] for v in r['measured']]
  rest={s for s,c,flag in r['measured'] if flag}
  assert not rest.intersection(r['nonzero']) and all(r['weights'][s]==0 for s in rest)
  if i and not skips and scene!='load-roll':assert len(r['nonzero'])==n
 return a


def metrics(a):
 active=a[next((i for i,r in enumerate(a) if r['trigger']),1):]
 return (a[-1]['skips'],sum(v[2] for r in a for v in r['measured']),sum(r['cycles']>=P for r in a),
         max(r['load'] for r in a),max(r['load'] for r in active),
         min(r['limit']-r['last_end'] for r in a),min(P-r['cycles'] for r in a),min(P-r['cycles'] for r in active))

def compare(job,a):
 ref=read(path86(*job))
 assert len(ref)==len(a)==job[2]
 for r,s in zip(a,ref):
  assert (r['types'],r['trigger'])==(s['types'],s['trigger'])
 old,new=map(metrics,[ref,a])
 matches=all(all(x[t]==y[t] for t in ('skips','pcm','measured','nonzero','weights')) for x,y in zip(a,ref))
 if not any(old[:3]):assert matches,(job,new,old)
 return [*job,ref[0]['load'],a[0]['load'],ref[0]['skips'],a[0]['skips'],old[0],new[0],old[2],new[2],int(matches)]

def collect(partial=False):
 out={}
 compared=[]
 for job in JOBS:
  scene,n,nb=job
  if partial and not complete(path(*job)):continue
  a=validate(job)
  if job in expand(ORIGINAL):compared.append(compare(job,a))
  m=metrics(a)
  out[(scene,n)]=(a,m)
  print(scene,n,nb,'skip,rest,late,max,active,guard,frame,active frame',m)
 print('runs',len(out),'blocks',sum(len(a) for a,m in out.values()),'cross-checked',len(compared),
       'PCM and cost matches',sum(x[-1] for x in compared))
 if not partial:
  assert len(compared)==len(expand(ORIGINAL))
  csvfile('comparison.csv','scene voices blocks first_pct86 first_pct87 skips_first86 skips_first87 skips86 skips87 late86 late87 pcm_and_cost_match'.split(),compared)
 return out

def export(out):
 assert len(out)==len(JOBS)
 rows=[];frames=[]
 for (scene,n),(a,m) in out.items():
  kit=ids(scene,n)
  rows.append([scene,n,len(a),total(kit),int(total(kit)<=352000),int(m[2]==m[1]==m[0]==0),*m])
  for r in a:
   skipped=[g[0]+1 for g in r['guard_trace'] if g[-1]]
   rest=[s+1 for s,c,idle in r['measured'] if idle]
   frames.append([scene,n,r['b']+1,int(r['trigger']),r['tail_clock'],r['limit'],r['load'],P-r['cycles'],
                  r['limit']-r['last_end'],len(skipped),len(rest),' '.join(map(str,skipped)),' '.join(map(str,rest))])
 csvfile('dsp.csv','scene voices blocks kit_cost_if_separate_tracks kit_fits_352k clean skips rest overruns load_max_pct active_peak_pct min_to_guard min_to_end min_active_to_end'.split(),rows)
 csvfile('blocks.csv','scene voices block trigger tail limit load_pct spare_to_end spare_to_limit skips rest skipped_slots resting_slots'.split(),frames)
 if ('6-late',16) in out:
  for x,y in zip(out['6-late',16][0][:5],out['6-init',16][0][:5]):
   assert x==y
if __name__=='__main__':
 partial='--partial' in sys.argv
 data=collect(partial)
 if not partial:export(data)

