"""HW85: replay only until the first divergent admission decision."""
import sys,csv
from guard85_trials import DIR,K,read,path,complete
from guard84_trials import path as path84
from guard83_results import names
from hw21_weights import weights
from verify85 import SHA
assert __debug__

# Bounds include one deliberately overloaded setup above a passing one
# unless the hardware's 16 DSP slots are reached.
SCENES={'6-serial':(16,[16]),'6-tonal':(16,[14,15,16]),
        '6-edge':(16,[11,12,13,14]),'6-dense':(24,[10,11,12,13]),
        '7-move':(24,[15,16]),'7-dense':(24,[12,13,14,15,16])}
START_ONLY={('6-edge',14),('6-dense',13),('7-dense',16)}
EXTENDED=[('7-move',16,48,10000),('6-tonal',16,32,8750)]
def window(scene,n):return 2 if (scene,n) in START_ONLY else SCENES[scene][0]
CONTROLS=[('custom',16,6),('kit-move',16,6),('load-roll',16,9),('8-pulse',16,6)]
P=666667
CAP=P//2+P//16+P//32+P//128
def limit(row,k):
 return min(CAP,max(P-P*k//100000-row['tail_clock'],P//4))

def validate(job,k):
 scene,n,nb=job
 f=path(*job,k)
 assert complete(f),f
 assert f.read_text().splitlines()[0].split()[1:]==[SHA,scene,str(n),str(nb)],f
 a=read(f)
 assert len(a)==nb
 skips=0
 for i,r in enumerate(a):
  assert r['b']==i and r['peak_bps']==11250 and r['period']==P and r['reserve']==k
  assert r['limit']==limit(r,k) and r['load']==round(r['cycles']/P*100,3)
  assert len(r['raw_last'])==len(r['guard_trace'])==len(r['pcm'])==n
  assert not r.get('stock_nonfinite') and not r.get('stock_nonfinite_post')
  if scene in SCENES:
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
    assert peak==max(seed*9//8+change,rec)
  assert skips==r['skips']
  assert [g[0] for g in r['guard_trace'] if not g[-1]]==[v[0] for v in r['measured']]
  rest={s for s,c,flag in r['measured'] if flag}
  assert not rest.intersection(r['nonzero']) and all(r['weights'][s]==0 for s in rest)
  if i and not skips and scene!='load-roll':assert len(r['nonzero'])==n
 return a

def first(a,k):
 # A no-skip result requires a complete trace. A failure is determined
 # by the first denial. No later decisions from another path are used.
 for r in a:
  lim=limit(r,k)
  for s,t,last,peak,pred,left,miss in r['guard_trace']:
   if t+pred>lim:return (r['b']+1,s+1,t+pred-lim)
   if miss:return None
 return ()
def same(a,k):
 return all((t+pred>limit(r,k))==bool(miss) for r in a for s,t,prev,peak,pred,left,miss in r['guard_trace'])
def compare(a,b,base=False):
 assert len(a)==len(b)
 for i,(r,s) in enumerate(zip(a,b)):
  fields=['types','weights','trigger','cycles','pcm','nonzero','measured','skips']
  if not base:fields+=['tail_clock','peak_inputs','raw_last']
  for key in fields:assert r[key]==s[key],(key,i)
  if base:assert r['limit']==s['limit']
  for x,y in zip(r['guard_trace'],s['guard_trace']):
   assert x[:3]==y[:3] and x[-1]==y[-1],(x,y,i)
   if not base:assert x[3:5]==y[3:5]
def metrics(a,k):
 assert same(a,k)
 rest=sum(flag for r in a for s,c,flag in r['measured'])
 return (a[-1]['skips'],rest,sum(r['cycles']>=P for r in a),
         max(r['load'] for r in a), max(r['load'] for r in a[1:]),
         min(limit(r,k)-r['last_end'] for r in a),
         min(P-r['cycles'] for r in a),min(P-r['cycles'] for r in a[1:]))
def max_reserve(a):
 # Largest integer in thousandths of a percent compatible with every voice.
 assert not a[-1]['skips']
 return min(((P-r['tail_clock']-t-pred+1)*100000-1)//P for r in a
            for s,t,prev,peak,pred,left,miss in r['guard_trace'] if t+pred>P//4)
def collect():
 results={};traces={};unknown=[];checks=0
 for scene,(nb,counts) in SCENES.items():
  for n in counts:
   job=scene,n,window(scene,n)
   runs={k:validate(job,k) for k in K if complete(path(*job,k))}
   for k,a in runs.items():
    if job[:2] in START_ONLY:assert a[-1]['skips'] and k==min(K)
    traces[(*job,k)]=a
    if k==12500:
     for ref in (11250,12500):
      f=path84(*job,ref)
      if complete(f):
       compare(a,read(f),True)
       break
    if not a[-1]['skips']:
     mx=max_reserve(a)
     assert first(a,mx)==() and first(a,mx+1)
   for k in K:
    options=[(src,a,first(a,k)) for src,a in runs.items() if first(a,k)!=None]
    if not options:
     unknown.append((*job,k));continue
    assert len(set(q[2] for q in options))==1,(job,k,[(x[0],x[2]) for x in options])
    src,a,denied=min(options,key=lambda x:(not same(x[1],k),abs(x[0]-k)))
    if k in runs:assert src==k
    for other,b,_ in options:
     if src!=other and same(b,k) and same(a,k):
      compare(a,b);checks+=1
    stats=metrics(a,k) if same(a,k) else None
    results[(scene,n,k)]=(src,denied,stats)
 return results,traces,unknown,checks

def maximum(results,scene,k):
 counts=SCENES[scene][1]
 ok=[n for n in counts if (scene,n,k) in results and not results[scene,n,k][1]]
 if not ok:return None
 n=max(ok)
 if n!=16 and (scene,n+1,k) not in results:return None
 return n
def export(name,head,lines):
 with (DIR/name).open('w',newline='',encoding='utf-8-sig') as file:
  w=csv.writer(file);w.writerow(head.split());w.writerows(lines)
def save(results,traces):
 body=[];frames=[]
 for (scene,n,k),(src,miss,stats) in results.items():
  category='direct' if src==k else ('same path' if stats else 'first skip only')
  body.append([scene,n,window(scene,n),k/1000,src/1000,category,int(not miss),*(miss or ['']*3),*(stats or ['']*8)])
 for (scene,n,nb,k),a in traces.items():
  for r in a:
   skip=[g[0] for g in r['guard_trace'] if g[-1]]
   rest=[s for s,c,f in r['measured'] if f]
   frames.append([scene,n,k/1000,r['b']+1,int(r['trigger']),r['tail_clock'],r['limit'],r['load'],P-r['cycles'],r['limit']-r['last_end'],
            len(skip),len(rest),' '.join(str(s+1) for s in skip),' '.join(str(s+1) for s in rest)])
 export('results.csv','scene voices blocks reserve_pct source_pct method no_skips first_denied_block first_denied_slot shortage skips rest overruns peak_pct active_peak_pct min_to_guard min_to_end min_active_to_end',body)
 export('blocks.csv','scene voices reserve_pct block trig tail limit load_pct spare_to_end spare_to_limit skips rest skipped_slots resting_slots',frames)
 export('polyphony.csv','scene '+' '.join(str(k/1000)+'%' for k in K),[[s,*[maximum(results,s,k) for k in K]] for s in SCENES])
def main():
 results,traces,unknown,checks=collect()
 print('reserve %',*[k/1000 for k in K])
 for scene in SCENES:
  print(scene,*[maximum(results,scene,k) or '-' for k in K])
 print('runs',len(traces),'blocks',sum(map(len,traces.values())),'checks',checks)
 print('unresolved',len(unknown),sorted(set((s,n) for s,n,b,k in unknown)))
 if '--partial' in sys.argv:return
 assert not unknown and all(maximum(results,s,k) for s in SCENES for k in K)
 save(results,traces)
if __name__=='__main__':main()
