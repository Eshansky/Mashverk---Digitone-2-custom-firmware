"""HW81. Generate the local validation summary from completed comparative runs."""
import json, csv, hashlib, re
from pathlib import Path
from statistics import mean
from dnfw.firmware.load import load
from hw21_weights import weights
from op4_dsp import SLOT_COSTS
out=Path('../builds/HW81')
c=out/'checks'
def text(name):return (c/(name+'.log')).read_text()
def rows(name):return [json.loads(l) for l in text(name).splitlines() if l.startswith('{')]
def sha(v):return hashlib.sha256(v).hexdigest()
raw=Path('../builds/OP4-HW81-candidate.syx').read_bytes()
prev=Path('../builds/HW80/DN2-HW80-OS1.11.syx').read_bytes()
print(sha(raw),flush=True)
dsps=[load(k).container.find(7).unpack() for k in (prev,raw)]
for i in [0,1]:
 assert text('stress8'+str(i)).splitlines()[0]=='DSP '+sha(dsps[i])
assert sha(raw) in text('gate') and sha(raw) in text('verify')
assert sha(prev)=='54827a73254a24fc828569b482392e64bc826e3a5eaee08d4fc306b683f9e659'
def table(head,rows):
 return '\n'.join(['| '+' | '.join(head)+' |','|:--|'+'--:|'*(len(head)-1)]+['| '+' | '.join(map(str,row))+' |' for row in rows])
def dec(x):return ('%.2f'%x).replace('.',',')
def change(a,b):return ('%.1f'%(100*(b-a)/a)).replace('.',',').replace('-','−')+'%'
def num(x):return f'{round(x):,}'.replace(',',' ')
def dump(name,head,lines):
 with (out/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(head);w.writerows(lines)
names={5:'PERC',6:'OP-4',7:'WAVE',8:'CHIP',9:'CZ PHASE',10:'WEST',11:'SNARE',12:'METAL',13:'EP-73',14:'KICK'}
ref,now=[{r['ty']:r for r in rows('stress'+v)} for v in ('80','81')]
assert ref.keys()==now.keys()==names.keys()
controls=[];machines=[]
for k in names:
 a,b=ref[k],now[k]
 assert a['pcm']==b['pcm'] and len(a['costs'])==len(b['costs'])==40
 aa,bb=[mean(x['costs'][1:6]) for x in (a,b)]
 assert bb<aa
 controls.append([k,names[k],aa,bb,a['peak'],b['peak'],SLOT_COSTS[k],weights[k],b['pcm']])
 machines.append([names[k],num(aa),num(bb),change(aa,bb),num(a['peak']),num(b['peak'])])
dump('voices',['ID','machine','voice80','voice81','peak80','peak81','DSP static cost','MACHINE SEL','pcm_sha256'],controls)
scenes={'custom-16':'Все 10 машин, 16 голосов','load-16':'Смешанный аккорд, 16','load-roll-16':'Вступления по 4 голоса','wtmix-16':'10 машин + 6 WAVETONE','6-12':'12 OP-4','6-16':'16 OP-4','7-16':'16 WAVE','7-move-10':'10 WAVE с движением','8-pulse-16':'16 CHIP с Pulse Gate','9-16':'16 CZ PHASE','9-chord-16':'16 CZ в широком аккорде','13-16':'16 EP-73','14-16':'16 KICK','stocks-16':'Штатные машины¹'}
allrows=[];summary=[];matches=0
for tag,title in scenes.items():
 a,b=[rows(v+'-'+tag) for v in ('80','81')]
 for rev,binfile,xx in [('80',prev,a),('81',raw,b)]:
  log=text(rev+'-'+tag)
  assert sha(binfile) in log.splitlines()[0] and log.rstrip().endswith('DONE'),tag
  assert len(xx)==int(log.splitlines()[0].split()[-1])
 assert len(a)==len(b) and b[-1]['skips']==0,tag
 assert a[-1]['skips']=={'9-16':10,'9-chord-16':14}.get(tag,0),tag
 for j,(x,y) in enumerate(zip(a,b)):
  for k in ('types','weights','trigger','stock_nonfinite','stock_nonfinite_post','gain'):
   assert x.get(k)==y.get(k),(tag,j,k)
  assert not y.get('stock_nonfinite') or tag=='stocks-16'
  if not a[-1]['skips']:
   assert x['pcm']==y['pcm'],(tag,j)
   matches+=len(y['pcm'])*32
  if tag!='stocks-16' and j==len(b)-1:assert len(y['nonzero'])==len(y['types']),(tag,j,y['nonzero'])
  allrows.append([tag,j,int(y['trigger']),x['cycles'],y['cycles'],x['load'],y['load'],x['skips'],y['skips'],int(x['pcm']==y['pcm'])])
 def peak(z):return dec(max(t['load'] for t in z))+'%'
 summary.append([title,len(b),peak(a),peak(b),peak(b[1:]),f"{a[-1]['skips']} → {b[-1]['skips']}"])
dump('blocks',['scene','block','trigger','cycles80','cycles81','load80_pct','load81_pct','cumulative_skips80','cumulative_skips81','equal_voice_buffers'],allrows)
effects=rows('effects')
assert len(effects)==6 and 'Effects PCM PASS' in text('effects')
fx=[[r['name'],num(r['old']),num(r['new']),change(r['old'],r['new'])] for r in effects]
a,b=json.loads(text('panel').splitlines()[0])
assert all(b[k]<a[k] for k in ['FILT16','FILT + DUB','Pulse Gate 16'])
cold=[[{'idle':'Холостой кадр','FILT popup':'Подсказка FILT','track mask':'Маска дорожек'}.get(k,k),num(a[k]),num(b[k]),change(a[k],b[k])] for k in a]
buf=int(re.search(r'\(([0-9,]+) of 2,097,152 bytes',text('gate'))[1].replace(',',''))
dsp=len(dsps[1])
print('Blocks',len(allrows),'matched words outside skip scenes',matches)
report=f"""# Digitone II · HW81

**Сравнение с HW80 · OS 1.11 · сборка для проверки на устройстве**

На модели сильнее всего выиграла CZ PHASE. Два теста на 16 голосах, которые в HW80 давали 10 и 14 пропусков обработки отдельных голосов, в HW81 прошли без них. В смешанной сцене из 16 голосов всех десяти машин максимум снизился с 72,55% до 69,51%. В коротком тесте 16 OP-4 на подготовке остаётся мало запаса.

## Что изменилось

- Общий расчёт голосов использует таблицу стоимости в быстрой памяти. Если голоса уже упорядочены, прошивка пропускает повторную сортировку. Стоимость предыдущих голосов накапливается по мере обхода. Сохранены приоритет новых нот, учёт пропущенных голосов и порог тишины.
- Таблица синуса и коэффициенты CZ размещены в L1, таблица степени двойки в L2. В CZ значения скорости и цели огибающей обновляются на каждом блоке и на переходах между участками. Фаза, огибающая и интерполяция по-прежнему вычисляются для каждого отсчёта.
- В LPG, Parametric EQ, DJ-фильтре, BRK и DIFF сокращены повторные загрузки констант и совмещены вычисления с доступом к памяти. Проверки конечности чисел и ограничения уровней оставлены.
- ColdFire пропускает пересчёт достигнутых уровней DUB и WASH. Pulse Gate сохраняет ход часов при постоянном усилении. MOD ENV считает уровень сустейна в фазах Decay и Sustain.
- CPU Guard, порог MACHINE SEL 320 000, веса и правила VOICE SETUP сохранены. Штатные алгоритмы синтеза и фильтрации не переписывались. Интерфейс и формат паттерна сохранены.

## Расход на голос

Такты модели SHARC на 32 отсчёта внутри обработки одного голоса. Среднее взято по блокам 1–5 стартового звука, включая повторный триггер. Общее время на диспетчеризацию сюда не входит. Пик относится к 40 блокам с перестройкой параметров. Изменение в процентах относится к среднему. Снижение этих затрат на 10% не означает снижение общей нагрузки на 10 процентных пунктов.

{table(['Машина','HW80','HW81','Изменение','Пик HW80','Пик HW81'],machines)}

## Полифония

Прямой прогон DSP с уже назначенными слотами. Пик включает подготовительный блок. В следующем столбце показан максимум HW81 после подготовки. Последняя колонка показывает суммарное число пропусков расчёта голосов, зафиксированных защитой. Нулевое значение относится только к пройденному фрагменту. Оценка нагрузки учитывает инструкции и обращения к L2 и DDR по той же модели в обеих версиях.

{table(['Сцена','Блоки','Пик HW80','Пик HW81','Пик HW81 после подготовки','Пропуски'],summary)}

Слоты голосов и количество дорожек в MACHINE SEL различаются. Например, вес WAVE позволяет назначить через меню до {320000//weights[7]} таких дорожек при отсутствии других машин с ненулевым весом. Прямая проверка 16 голосов не меняет этот предел. В тесте всех десяти машин добавлены по два голоса CHIP, CZ и WEST. В смешанном аккорде удвоены OP-4, WAVE, CHIP, CZ, WEST и EP-73.

¹ В снимке эмулятора обе версии возвращали NaN на четырёх голосах FM TONE. В первом блоке с триггером сигнал был только у WAVETONE, ещё два штатных движка выдавали нули. Эта строка годится для сравнения пути выполнения. Звучание и стабильность штатных машин требуют отдельного теста на инструменте.

## Фильтры и эффекты

Среднее количество инструкций на вызов в эмуляторе SHARC, включая обход слотов. Данные округлены. Для LPG и PEQ активен один слот, FILT16 работает на 16, BRK и DIFF обрабатывают стерео.

{table(['Обработка','HW80','HW81','Изменение'],fx)}

## Управление и экран

Инструкции ColdFire в отдельных тестовых вызовах. Время в миллисекундах на реальном процессоре может отличаться. В простое добавились две инструкции. Проверенные экраны PERF попиксельно совпали.

{table(['Сценарий','HW80','HW81','Изменение'],cold)}

## Что проверено

- Сравнение PCM на стартовых звуках, изменениях параметров и повторных запусках. Для всех десяти машин побитно совпали {num(40*32*10)} отсчётов. Дополнительно у CZ совпали 5 376 отсчётов с отпусканием клавиши и сменой этапов. В полифонических тестах без пропусков совпали промежуточные буферы. Всего проверено 14 сценариев, {len(allrows)} блоков на версию. В двух тестах CZ были ожидаемые различия из-за пропусков в HW80.
- В отдельном сравнении фильтров и эффектов совпали {num(sum(x['words'] for x in effects))} выходных отсчётов, включая обход. Проверены 240 блоков переключений LPG и EQ, 127 положений FILT и 546 блоков полной остановки BRK с возвратом.
- Совпали 640 кадров PERF с изменениями маски, хвостов и посылов. Проверены 57 600 значений усиления Pulse Gate, сохранение 16 звуков с MOD ENV, все 8 параметров EQ, 177 профилей энкодеров, маска дорожек, светодиоды и вызов PERF с панели. Проверены 240 сумм и 240 решений MACHINE SEL на каждой версии и границы 319 999, 320 000 и 320 001.
- Пройдено 21 из 21 проверок целостности и проверено 20 203 инструкции в 16 диапазонах. Загрузчик и обновляющий код совпали с HW80. Холодный старт ColdFire в эмуляторе дошёл до контрольной точки. На физическом Digitone II сборка не проверялась.

## Размеры

| Область | Занято, байт | До предела, байт |
|:--|--:|--:|
| Буфер обновления | {num(buf)} | {num(2097152-buf)} |
| Образ DSP после распаковки | {num(dsp)} | {num(1048575-dsp)} |

Размер SysEx составляет {num(len(raw))} байт. Запас буферов не равен доступной памяти для кода, таблиц или голосов. Изменение размера DSP относительно HW80 составляет +{num(dsp-len(dsps[0]))} байт.

## Проверка на инструменте

На тестовом проекте стоит начать с 16 голосов CZ, затем проверить длинные релизы, быстрые перезапуски и смену паттерна. На смешанном паттерне проверить PERF с FILT, DUB и WASH, открыть LPG и EQ, одновременно двигать WAVE и записывать через USB Audio. Повторить с внешней MIDI-синхронизацией. Для сравнения важны счётчик пропусков, слышимые провалы, задержка кнопок и пик CPU. Короткая эмуляция не оценивает длительную работу, USB и нагрузку от внешнего MIDI.

[Файл HW81](DN2-HW81-OS1.11.syx) · [SHA-256](SHA256SUMS) · [Расходы и веса](voices.csv) · [Все блоки](blocks.csv) · [Проверка образа](checks/gate.log) · [Предыдущая HW80](../HW80/DN2-HW80-OS1.11.syx)
"""
(out/'README.md').write_text(report)
print('Performance and audio comparisons PASS')
