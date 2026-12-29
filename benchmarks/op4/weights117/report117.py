"""Generate the local note and table from the measured sheets."""
import csv,json,statistics
from pathlib import Path
from itertools import groupby
from build117 import p,prev,weights,calc
def rows(k):
 with (p/(k+'.csv')).open() as f:return list(csv.DictReader(f))
def require(nums):
 for name,n in nums.items():
  r=rows(name);assert len(r)==n,(name,len(r))
  if name in ['poly','grid','chords','stress','sustain']:assert all(int(x['skips'])==0 for x in r)
def fmt(n):return f'{n:,}'.replace(',',' ')
def pct(num):return ('%.2f'%num).replace('.',',')+'%'
def score(items):
 assert list(range(len(items)))==[int(t['block']) for t in items]
 assert max(int(i['active']) for i in items)>=int(items[0]['voices'])
 vals=[int(i['cycles'])*100/666667 for i in items]
 return statistics.mean(vals[32:]),max(vals)
def generate():
 require({'grid':2112,'poly':2112,'chords':1120,'stress':3328,'sustain':6144,'mix':1792,'boundary':2464,'longmix':4608,'selector':2538})
 raw=rows('poly')+rows('grid')
 r=raw+rows('stress')
 assert max(int(x['peak_voice']) for x in r if x['machine']=='VECTOR')<=calc()[16]
 assert max(int(x['peak_voice']) for x in r if x['machine']=='SPECTRAL')<=calc()[17]
 j=0
 def line(label,k,n,patch='init',chord=False):
  nonlocal j
  nums=[]
  for d in ('0','1'):
   t=[x for x in (rows('chords') if chord else r) if x['machine']==k and x['voices']==str(n) and x['disp']==d and x.get('patch','init')==patch]
   nums+=score(t)
   if patch=='init' and not chord and k!='DUO':j+=1
  return '| '+label+' | '+' | '.join(pct(v) for v in nums)+' |'
 table=[]
 for k in ('VECTOR','SPECTRAL'):
  for n in range(1,17):
   rendered=line(str(n)+' × '+k,k,n)
   if n in (1,8,12,16):table.append(rendered)
 assert j==64
 table.extend([line('8 VECTOR + 8 SPECTRAL','DUO',16),line('16 VECTOR с морфом','VECTOR',16,'morph'),line('16 SPECTRAL с двумя гармониками','SPECTRAL',16,'sparse'),line('16 VECTOR на T1','16',16,chord=True),line('16 SPECTRAL на T1','17',16,chord=True)])
 w=weights()
 assert w[16:]==(8519,7348)
 with (p/'weights.csv').open('w')as f:
  out=csv.writer(f)
  out.writerow('id name fixed116 peak116 fixed117 guard116 guard117 total16 available16'.split())
  for k,name,guard in [(16,'VECTOR',12000),(17,'SPECTRAL',14000)]:out.writerow([k,name,prev[k],calc()[k],w[k],guard,guard,16*w[k],352000-16*w[k]])
 def selections(v):
  a={tuple(int(z[k]) for k in ('op4','wave','vector','spectral')) for z in rows('selector') if z['hw']==str(v) and z['allowed']=='1'}
  return {t for t in a if sum(t)==16}
 a,b=selections(116),selections(117)
 assert a<b and (len(a),len(b))==(739,879)
 l=rows('longmix');assert all(int(t['skips'])==0 and int(t['rendered'])==16 for t in l)
 mix=rows('mix')+rows('boundary')
 def skip(k,op,fx):
  z=[i for i in mix if int(i['machine'])==k and int(i['op4'])==op and int(i['disp'])==fx and i['stress']=='1']
  assert len(z)==112
  return int(z[-1]['skips'])
 for k,last in [(16,8),(17,9)]:
  for op in range(5,12 if k==16 else 13):
   for fx in range(2):assert (skip(k,op,fx)==0)==(op<=last)
 assert all(i['skips']=='0' for i in mix if i['stress']=='0')
 combined=[]
 for k,op in [(16,8),(17,9)]:
  vals=[]
  for fx in (0,1):
   s=[int(x['cycles'])*100/666667 for x in l if int(x['machine'])==k and int(x['disp'])==fx]
   assert len(s)==1152
   vals+=[statistics.mean(s[32:]),max(s)]
  combined.append('| '+str(op)+' OP-4 + '+str(16-op)+' '+('VECTOR' if k==16 else 'SPECTRAL')+' | '+' | '.join(pct(x)for x in vals)+' |')
 head='| Сценарий | BYPASS, средняя | Пик | Disperser, средняя | Пик |\n|---|---:|---:|---:|---:|'
 doc=f"""# Digitone II · HW117 · OS 1.11

## Полифония и фиксированные веса

В эмуляторе VECTOR и SPECTRAL отработали весь диапазон от одного до 16 голосов без пропусков. Результат одинаков для BYPASS и Disperser. Максимум для этих машин уже составлял 16 голосов в HW116. Изменение позволяет выбирать больше сочетаний машин в смешанных китах.

| Машина | Фиксированный вес HW116 | Пик на голос | Фиксированный вес HW117 | За 16 голосов | Остаток до 352 000 |
|---|---:|---:|---:|---:|---:|
| VECTOR | 15 000 | 6 815 | 8 519 | 136 304 | 215 696 |
| SPECTRAL | 17 500 | 5 878 | 7 348 | 117 568 | 234 432 |

Остаток относится к фиксированной сумме весов. Устройство располагает 16 голосовыми слотами. Положительный остаток при 16 занятых слотах не добавляет голосов.

В таблице ColdFire для выбора машин и в копии для SHARC изменены только позиции 16 и 17. Алгоритм CPU Guard, его стартовые оценки 12 000 и 14 000, все коэффициенты, остальные машины, лимит 352 000 и обработка звука сохранены. Disperser потребляет время на этапе обработки эффектов. Его стоимость не входит в вес синтезатора.

## Измеренная нагрузка всего тракта

{head}
{chr(10).join(table)}

По умолчанию каждая нота занимает отдельную дорожку. В строках с T1 все 16 голосовых слотов направлены на первую дорожку. Для смешанного кита взято по восемь голосов двух машин. Среднее на стартовых звуках вычислено по последним 64 блокам из 96. Пик включает первые блоки. За 32 отсчёта при 48 кГц проходит ⅔ мс. Для морфа взяты формы 7, 56, 105 и 121. Для SPECTRAL с двумя гармониками оставлены H1 и H3. Значения эффекта в порядке передачи составляют 43, 56, 127, 127, 73, 65, 85 и 127.

Сравнение звука с HW116 прошло побитово на 8 672 парах блоков. Проверены выходные буферы голосов и стереосумма. Дополнительно HW117 прошла 6 144 блока с повторными атаками и включением и отключением Disperser на полных 16 голосах. Счётчик пропусков оставался нулевым.

## Киты с OP-4

В эмуляторе ColdFire перебраны 969 вариантов заполнения 16 дорожек машинами OP-4, WAVE, VECTOR и SPECTRAL без учёта перестановок. Из них меню принимает 879 в HW117 и 739 в HW116. Все 739 прежних сочетаний по-прежнему доступны. Проверка на границе пропускает сумму 352 000 и отклоняет 352 003.

На стартовых звуках в серии по 112 блоков сыграли 11 OP-4 + 5 VECTOR и 12 OP-4 + 4 SPECTRAL. Сумма весов составляет 338 275 и 351 952 соответственно. В обоих режимах все 16 голосов обработаны без пропусков.

**Тяжёлый патч OP-4.** Все четыре оператора с формой 9, отдельными фильтрами и обратной связью. У VECTOR четыре промежуточные формы, у SPECTRAL открыты восемь гармоник. При последовательной замене голосов синтезатора на OP-4 проверены варианты от 5 до 11 OP-4 с VECTOR и от 5 до 12 с SPECTRAL. OP-4 занимал первые дорожки. В таблице последние сочетания без пропусков. Их дополнительно проверили на 1 152 блоках с повторными атаками каждые 128 блоков.

{head}
{chr(10).join(combined)}

В коротком тесте на 112 блоках с тяжёлым звуком при 9 OP-4 + 7 VECTOR счётчик пропусков увеличился на {skip(16,9,0)} в BYPASS и на {skip(16,9,1)} с Disperser. При 10 OP-4 + 6 SPECTRAL он увеличился на {skip(17,10,0)} и {skip(17,10,1)} соответственно. Счётчик учитывает каждый пропущенный голос в каждом блоке. Эти результаты зависят от патча, порядка запуска и положения голосов. Для плотной партии с USB и дополнительными эффектами стоит оставить запас.

## Методика

Для веса взят максимальный интервал на голос между двумя чтениями EMUCLK в прошивке HW116. Он включает служебные операции вокруг осцилляторов. В двух сериях получено 32 928 измерений. Проверены первый блок, повторные атаки, плотные тембры, переключение машин, морфинг, крайние частоты, нулевые уровни и возврат гармоник. К пику добавлено 25% с округлением вверх. Правило применяется только при подготовке фиксированной таблицы.

Модель SHARC учитывает инструкции и задержки памяти по формуле N + 0,9 × (10 × DDR + 4 × L2). На блок отведено 666 667 тактов. Время после синтезаторов передаётся в модель счётчика простоя. Решение о пропуске принимает код самой прошивки. На аппаратном Digitone II эта сборка ещё не проверена. Нагрузка USB и фоновые задержки устройства могут изменить результат. Перед установкой сохрани проект, банк семплов и копию рабочей прошивки.

Холодный запуск ColdFire проверен дважды с разным начальным содержимым памяти. SHARC загрузил обе новые записи фиксированной таблицы. Первые 128 пакетов после автоматического запуска звука совпали с HW116, DSP обработал все 128 без пропусков.

## Файлы проверки

- [Веса](weights.csv), [основная калибровка](checks/calibration.csv) и [крайние настройки](checks/edge.csv)
- [Обычные голоса](checks/poly.csv), [остальные значения полифонии](checks/grid.csv), [аккорды](checks/chords.csv), [движение параметров](checks/stress.csv) и [смена инсерта](checks/sustain.csv)
- [Выбор машин](checks/selector.log), [смешанные киты](checks/mix.csv), [границы с OP-4](checks/boundary.csv) и [повторные атаки](checks/longmix.csv)
- [Сборка](checks/build.log), [запуск SHARC](checks/dsp.log), [запуск с пустой памятью](checks/cold-zero.log), [запуск с заполненной памятью](checks/cold-117.log) и [первые 128 пакетов](checks/automatic.log)
- [Контрольная сумма](SHA256SUMS)
"""
 return doc
if __name__=='__main__':print(generate().split('## Методика')[0][-850:])
