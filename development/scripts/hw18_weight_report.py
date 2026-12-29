from pathlib import Path
import json,csv,statistics
root=Path('../benchmarks/op4/hw18/weights')
dst=Path('../builds/HW18')
r={}
for i in range(3):
 for l in (root/f'{i}.log').read_text().splitlines():
  n,v=json.loads(l);assert len(v)==12;r[n]=v
assert len(r)==19
names=['OP-4','WAVE','CHIP','CZ','ANA']
old=dict(zip(names,[37830,54674,28913,29376,11278]))
mix={n:[] for n in names}
for t,order in [('ana8',['ANA']*8),('anamix',['ANA']*4+['WAVE','CHIP','CZ','OP-4','TRX-BD','TRX-SD'])]:
 for l in (dst/'checks'/(t+'.log')).read_text().splitlines():
  if l.startswith('{'):
   x=json.loads(l)
   if x['b']==0:continue
   for n,y in zip(order,x['cost']):mix.setdefault(n,[]).append(y)
long=json.loads((root/'ana_long.log').read_text())[1]
with (dst/'HW18-weights.csv').open('w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['Машина','Старый вес трека','Старт одного голоса','Пик на штатных настройках после старта','Пик с изменениями параметров','Пик ANA с хорусом отдельно','Пик в многоголосном тесте после старта','Максимум за все прогоны на один голос'])
 for n in names+sorted(set(r)-set(names)):
  c=[x[0] for x in r[n]]
  cols=[c[0],max(c[1:6]),max(c[6:]),max(x[0] for x in long[16:]) if n=='ANA' else 0,max(mix.get(n,[0]))]
  w.writerow([n,old.get(n,45035),*[x or '' for x in cols],max(cols)])
  print(n,max(cols))
