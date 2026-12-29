from pathlib import Path
import json,csv
out=Path('../builds/HW21')
with (out/'ANA-stress.csv').open('w',encoding='utf-8-sig') as file:
 writer=csv.writer(file,delimiter=';')
 writer.writerow(['Сборка','Блок','Запуск аккорда','Оценка загрузки DSP в %','Пропуски',*[f'Голос {i+1}, тактов' for i in range(8)]])
 for rev in (20,21):
  rows=[json.loads(line) for line in (out/f'checks/stress{rev}.log').read_text().splitlines() if line.startswith('{')]
  assert len(rows)==24
  assert [r['b'] for r in rows if r['trigger']]==[1,22]
  for r in rows:
   assert len(r['voice'])==8 and not (r['skips'] or r['bad_raw'] or r['bad_post'])
   if r['b']>0:assert all(y>0 for y in r['raw'])
   writer.writerow([rev,r['b'],int(r['trigger']),r['load'],r['skips'],*r['voice']])
  peak=max(max(r['voice']) for r in rows)
  print(rev,peak,max(r['load'] for r in rows),max(r['load'] for r in rows[1:]))
  assert 1.25*peak<=11000
