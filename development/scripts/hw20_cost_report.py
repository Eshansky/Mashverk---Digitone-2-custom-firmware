"""Summarize C4-E4-G4 three-voice test on HW19/20. Run hw20_compare first."""
from pathlib import Path
import json,csv,statistics
root=Path('../benchmarks/op4/hw20/cost')
labels={'old':'HW19 ANA 101 со встроенным VCF','70':'HW20 ANA без фильтра','60':'HW20 ANA + 101 LP','61':'HW20 ANA + 101 HP','40':'HW20 ANA + Legacy LP','41':'HW20 ANA + Legacy HP'}
data={k:[json.loads(s) for s in (root/(k+'.log')).read_text().splitlines() if s.startswith('{')] for k in labels}
avg=statistics.mean
for k,rows in data.items():
 assert len(rows)==5,k
 for i,x in enumerate(rows):
  assert len(x['voice'])==3 and not (x['bad_raw'] or x['bad_post'] or x['skips'])
  if k!='old':
   assert x['dry']==data['70'][i]['dry'] and x['voice']==data['70'][i]['voice']
with (root/'DSP-HW20.csv').open('w',encoding='utf-8-sig') as file:
 out=csv.writer(file,delimiter=';')
 out.writerow(['Сценарий','Блок','ANA C4','ANA E4','ANA G4','Фильтр на голос относительно HW20 без фильтра','Разница с HW20 без фильтра на трёх голосах в тактах','Разница по DSP в процентных пунктах'])
 for k,rows in data.items():
  values=[]
  for i,x in enumerate(rows):
   if i==0:continue
   flt=(x['cycles']-data['70'][i]['cycles'])/3
   out.writerow([labels[k],'Запуск' if i==1 else f'Удержание {i-1}',*x['voice'],round(flt,2) if k!='old' else '',round(3*flt),round(300*flt/666667,4)])
   values.append([avg(x['voice']),flt,x['cycles'],x['load'],x['flt']])
  print(k,'start',values[0],'held',[round(avg(v),3) for v in zip(*values[1:])])
