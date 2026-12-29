"""Summarize paired replays of HW117 and HW118 from local measurements."""
from build118 import p,ref,calibrate
import csv, statistics
def rows(name):
 with (p/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def fmt(n):return f'{n:,}'.replace(',',' ')
def load_str(x):return f'{x:.2f}'.replace('.',',')+' %'
def series(r,**criteria):
 return [x for x in r if all(x[k]==str(v)for k,v in criteria.items())]
def cpu(z):
 assert [int(x['block'])for x in z]==list(range(len(z)))
 assert all(int(x['skips'])==0 for x in z)
 vals=[int(x['cycles'])*100/666667 for x in z]
 return load_str(statistics.mean(vals[32:])),load_str(max(vals))
def generate():
 counts=dict(poly=2112,grid=2112,chords=1120,stress=3328,sustain=6144,switch=6144,mix=1792,boundary=2464,threshold=9216,longmix=4608,diagnose=1792,dispatch=1792,calibration=1124,edge=1024)
 data={n:rows(n) for n in counts}
 for name,num in counts.items():assert len(data[name])==num,name
 for name in ('calibration','edge','poly','grid','stress','chords','sustain','longmix'):
  fname=name+'.csv'
  assert (p/fname).read_bytes()==(ref.p/fname).read_bytes(),name
  if name not in ('calibration','edge'):assert all(int(x['skips'])==0 for x in data[name])
 init=[x for x in data['switch'] if int(x['block'])%3==0]
 assert len(init)==2048
 peaks=calibrate()
 with (p/'guard.csv').open('w')as f:
  w=csv.writer(f);w.writerow(['id','name','fixed','peak117','peak118','last117','last118'])
  for k,name in ((16,'VECTOR'),(17,'SPECTRAL')):
   old=(12000,14000)[k-16];new=peaks[k-16]
   assert {tuple(int(x[j]) for j in ('old_peak','new_peak','old_last','new_last'))for x in series(init,key=k)}=={(old,new,old//2,new//2)}
   w.writerow([k,name,ref.weights()[k],old,new,old//2,new//2])
 table=[]
 for mach,label in [('VECTOR','16 VECTOR'),('SPECTRAL','16 SPECTRAL'),('DUO','8 VECTOR + 8 SPECTRAL')]:
  z=data['poly']+data['grid']
  if mach!='DUO':
   for fx in (0,1):assert {int(x['voices'])for x in series(z,machine=mach,disp=fx,patch='init')}==set(range(1,17))
  table.append('| '+label+' | '+' | '.join(' / '.join(cpu(series(z,machine=mach,voices=16,patch='init',disp=fx))) for fx in (0,1))+' |')
 mix=data['mix']+data['boundary']
 assert all(x['skips']=='0' for x in mix if x['stress']=='0')
 for k,op in ((16,8),(17,9)):
  for fx in (0,1):
   for n in range(5,op+2):
    t=series(mix,machine=k,stress=1,disp=fx,op4=n)
    assert len(t)==112 and (int(t[-1]['skips'])==0)==(n<=op)
  assert all(int(x['rendered'])==16 for x in data['longmix'])
  table.append('| '+str(op)+' OP-4 + '+str(16-op)+' '+('VECTOR' if k==16 else 'SPECTRAL')+' | '+' | '.join(' / '.join(cpu(series(data['longmix'],machine=k,op4=op,disp=fx)))for fx in (0,1))+' |')
 for k,op,expect in ((16,9,(1,0)),(17,10,(28,25))):
  for fx in (0,1):
   for v,s in zip((117,118),expect):
    a=series(data['threshold'],machine=k,op4=op,disp=fx,revision=v)
    assert len(a)==1152 and int(a[-1]['cum_skips'])==s==int(a[-1]['missing'])
 dispatch=[]
 for k,op in [(16,9),(17,10),(17,11),(17,12)]:
  values=[]
  for fx in (0,1):
   results=[]
   for v in (117,118):
    z=series(data['dispatch'],machine=k,op4=op,disp=fx,hw=v)
    assert len(z)==112
    total,a,b=[sum(int(x[j])for x in z)for j in ('count','op_renders','other_renders')]
    assert total==a+b
    results.append((sum(int(x['skipped_mask'],16).bit_count()for x in z),total,a,b))
   values.append(results)
  assert values[0]==values[1]
  dispatch.append('| '+str(op)+' OP-4 + '+str(16-op)+' '+('VECTOR' if k==16 else 'SPECTRAL')+' | '+' | '.join(fmt(a)+' → '+fmt(b)for a,b in zip(*values[0]))+' |')
 return f"""# Digitone II · HW118

## Стартовые оценки CPU Guard

В 32 928 замерах стоимости голосов на SHARC максимумы составили 6 815 и 5 878 тактов. При инициализации голоса прошивка записывает максимум в поле пиковой стоимости и половину этого числа в поле последней стоимости. Далее она использует собственные замеры.

| Машина | Стартовый пик, HW117 → HW118 | Последняя стоимость при старте | Фиксированный вес |
|---|---:|---:|---:|
| VECTOR | 12 000 → 6 815 | 6 000 → 3 407 | 8 519 |
| SPECTRAL | 14 000 → 5 878 | 7 000 → 2 939 | 7 348 |

Коэффициент последней стоимости ×1,25, пиковой ×1,125, резерв 10 % и лимит 352 000 сохранены. В распакованном образе изменены только два значения таблицы SHARC. Код синтеза, эффекты и ColdFire совпадают с HW117.

## Полифония и нагрузка

Во всех пяти строках прошли все 16 голосов. В каждой ячейке указаны средняя нагрузка после первых 32 блоков и пик за весь прогон. В правом столбце Disperser включён на всех 16 дорожках.

| Состав | Bypass, средняя / пик | Disperser, средняя / пик |
|---|---:|---:|
{chr(10).join(table)}

Первые три строки измерены на начальных настройках за 96 блоков. Две последние используют тяжёлый патч OP-4, 1 152 блока и одновременный повторный запуск через каждые 128 блоков. Оба этих состава прошли и проверку с более частыми атаками. На обычном патче также прошли 11 OP-4 + 5 VECTOR и 12 OP-4 + 4 SPECTRAL.

## Пограничные режимы

При запусках каждые 128 блоков у 9 тяжёлых OP-4 + 7 VECTOR счётчик пропусков снизился с 1 до 0 за 1 152 блока. У 10 OP-4 + 6 SPECTRAL он снизился с 28 до 25. В обоих случаях результат совпал с Disperser и без него.

Ниже отдельная проверка с атаками на блоках 1, 48 и 80. Слева и справа от стрелки указаны HW117 и HW118. OP-4 занимают первые дорожки. Порядок дорожек и частота атак могут влиять на результат.

| Состав | Пропуски CPU Guard | Вызовы синтеза из 1 792 | Из них OP-4 | Из них VECTOR или SPECTRAL |
|---|---:|---:|---:|---:|
{chr(10).join(dispatch)}

Один пропуск означает один голос в одном аудиоблоке. Одна нота может затронуть много блоков. Счётчик защиты учитывает только её прямые отказы. Для оценки перегрузки дополнительно зарегистрированы фактические вызовы синтеза по каждой дорожке. При 11 OP-4 число вызовов SPECTRAL снизилось на 29 при прежней сумме. При 12 OP-4 общая сумма снизилась на 39. Для таких сочетаний новая оценка не гарантирует улучшения.

## Проверки

- Два холодных старта ColdFire, старт SHARC из собранного файла, автоматический запуск звука и 128 аудиопрерываний. Все 128 стартовых пакетов совпали с HW117.
- Проверены от 1 до 16 голосов, аккорды на одной дорожке, смена машин, модуляции и повторное включение Disperser. В парных прогонах без перегрузки 9 056 аудиоблоков побитово совпали с HW117. Проверены 2 048 инициализаций голосов.
- Все цифры получены на эмуляторе с моделью задержек L2 и DDR при периоде 666 667 тактов. На физическом Digitone II эта сборка пока не проверена.

[Таблица CPU Guard](guard.csv) · [Калибровка](checks/calibrate.log) · [Полифония](checks/poly.log) · [Длинные серии](checks/longmix.log) · [Пограничные серии](checks/threshold.log) · [Вызовы синтеза по дорожкам](checks/dispatch.csv) · [Загрузка](checks/automatic.log) · [SHA-256](SHA256SUMS)
"""
if __name__=='__main__':print(generate())
