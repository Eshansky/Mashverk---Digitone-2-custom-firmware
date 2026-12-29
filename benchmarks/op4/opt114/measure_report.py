"""Compare HW113a/HW114 timing traces. Invalid warmup words are never used as audio results."""
from pathlib import Path
import csv,json,statistics
p=Path(__file__).resolve().parent
def log(name):
 return (p/(name+'.log')).read_text()
def read(name):
 raw=log(name)
 assert raw.rstrip().endswith('PASS'),name
 return [json.loads(r) for r in raw.splitlines() if r.startswith('{"')]
def ru(x):return ('%.2f'%x).replace('.',',')
def label(k,d):
 if k=='instruments':return ['PERC','OP-4','WAVE','CHIP','CZ PHASE','WEST','SNARE','METAL','EP-73','KICK','TWIN'][int(d['case'])-5]
 if k=='va':return 'WAVETONE · '+{0:'Bypass',1:'Freq Shift',2:'Tape',5:'Reverse'}[d['machine']]+' · ANLG '+str(d['anlg'])
 if not d['n']:return 'Без нот'
 return {'mix':'TWIN · два слоя','setFX':'6 TWIN + 10 машин, фильтры и инсерты','var':'TWIN · дробный строй','tape':'TWIN · Tape','edge':'TWIN · граница 64 отсчётов','rev':'TWIN · реверс, HP, петля'}[d['case']]
tables={}
rows=[]
for k,n in [('mixed',24),('instruments',33),('va',24)]:
 a,b=[read(v+'-'+k) for v in ['113a','114']]
 assert len(a)==len(b)==n
 table=['| Тест | Голосов | HW113a | HW114 | Выигрыш, п.п. | Макс. HW113a | Макс. HW114 |','|---|---:|---:|---:|---:|---:|---:|']
 for i,(x,y) in enumerate(zip(a,b)):
  assert x['hw']=='113a' and y['hw']=='114'
  assert all(x.get(q)==y.get(q) for q in ['case','machine','anlg','n','b','hf','osc','dest','decimated','src','finite'])
  assert x['skip']==y['skip']==0 and x['b']==i%3
  valid=x.get('finite',1)
  assert bool(valid)==(k!='mixed' or i>1)
  rows.append([k,label(k,x),x['n'],x['b'],x['cycles'],y['cycles'],x['load'],y['load'],round(x['load']-y['load'],4),x['skip'],y['skip'],valid])
  if i%3!=2:continue
  peaks=[max(d['load'] for d in z[i-2:i+1] if d.get('finite',1)) for z in (a,b)]
  if k=='mixed' and i==2:pk=['—','—']
  else:pk=[ru(t) for t in peaks]
  table.append('| '+' | '.join([label(k,x),str(x['n']),ru(x['load']),ru(y['load']),ru(x['load']-y['load']),*pk])+' |')
 tables[k]='\n'.join(table)
with (p/'load.csv').open('w',encoding='utf-8-sig') as f:
 w=csv.writer(f)
 w.writerow(['group','test','voices','block','cycles113a','cycles114','load113a_pct','load114_pct','saved_pp','skipmask113a','skipmask114','finite_observed'])
 w.writerows(rows)
long=list(csv.DictReader((p/'long.csv').open()))
assert len(long)==2160
delta=[]
for k in ('hybrid','sampler','boundary'):
 def cost(r,v):return int(r[v+'_ins'])+.9*(10*int(r[v+'_ddr'])+4*int(r[v+'_l2']))
 savings=[(cost(r,'113a')-cost(r,'114'))*100/666667 for r in long if r['case']==k]
 assert len(savings)==720 and min(savings)>0
 delta.append(ru(statistics.mean(savings)))
print('81 paired timing blocks, both boot fragments, 2160 sustained pairs PASS',delta)
