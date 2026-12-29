from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
import json, csv,shutil,sys
here=Path(__file__).resolve().parent
out=here/'deliver144';out.mkdir(exist_ok=True)
file='DN2-HW144-OS1.11.syx'
digest='bfcada3c10bc9595c01617869d684369b3e2677758920ed99e6334fa33f443b1'
dsp='249a8b71a923da0dba7e9753676d0f20ffad5f474e293574c57e9ce799511e84'
assert sha256((here/'stage'/file).read_bytes()).hexdigest()==digest
assert sha256((here/'final7.bin').read_bytes()).hexdigest()==dsp
def passed(name,*values):
 text=(here/(name+'.log')).read_text()
 assert 'Traceback' not in text and 'AssertionError' not in text,name
 for v in values:assert v in text,(name,v)
 return text
a,b=[json.loads((here/(f+'144.json')).read_text())for f in ['ref','new']]
assert len(a)==len(b)==39 and all(v[3]>0 and v[4]==a[k][4] and v[2]==a[k][2]==0 for k,v in b.items())
passed('new144','complete 39 '+dsp)
passed('package','(21/21)',digest)
passed('cfcheck144',digest,'2808','160 saved and reloaded','Isolation PASS')
passed('suite144',digest,dsp,'PASS mixed GATED','rejects all 12','BUS suite PASS')
passed('motion144',dsp,'transition max delta 0.0','PASS neutral switching')
passed('gate144',digest,'PASS THRU 0 voices -> GATED 2 voices -> THRU 0','PASS stereo')
passed('pulsecheck144',digest,'PASS Pulse Gate')
passed('sources144',digest,'PASS solo trim')
passed('followcheck144',digest,'gate DSP check completed')
passed('audit144',digest,'352000 limit verified')
passed('different144',dsp,'PASS independent, crossing, near-full groups')
passed('bank144',digest,'PASS CYCLE 75 prepared WAVs, TWIN 64 fixtures, all PCM, no writes')
passed('moretests144','PASS change and mixed 16 lanes')
for name,label in [('motion144','skipped blocks '),('different144','skipped blocks '),('suite144','skips ')]:
 counts=[int(line.split(label)[1].split()[0]) for line in passed(name).splitlines() if label in line]
 assert counts and not any(counts),(name,counts)

names={0:'FM TONE',1:'WAVETONE',2:'FM DRUM',3:'SWARMER',5:'PERC',6:'OP-4',8:'CHIP',9:'CZ PHASE',10:'WEST',11:'SNARE',12:'METAL',13:'EP-73',14:'KICK',15:'TWIN',16:'VECTOR',17:'SPECTRAL',18:'CYCLE',20:'STRING',21:'LOGIC'}
fxs={0:'—',1:'FREQ SHIFT',0x4000:'TAPE',0x5000:'DISPERSER',0x5080:'COMP',0x6000:'WAVEFOLD',0x6080:'DUB ECHO',0x7000:'REVERSE'}
filts={0:'0',6:'LPG',7:'PAR EQ',8:'FORMANT',9:'DUAL PEAK',10:'ACID LP'}
rows=[]
with (out/'DSP.csv').open('w',newline='',encoding='utf-8-sig')as f:
 w=csv.writer(f);w.writerow(['SYN','voices','FLTR id','FX','HW143 mean %','HW144 mean %','HW143 peak %','HW144 peak %','HW144 skips','shared output SHA256'])
 for k,v in b.items():
  t,n,fl,fx=map(int,k.split('-'))
  w.writerow([names[t],n,fl,fxs[fx],a[k][0],v[0],a[k][1],v[1],v[2],v[4]])
  if not fl and not fx:rows.append('| '+names[t]+f' | {a[k][0]:.2f} | {v[0]:.2f} | {v[1]:.2f} |'.replace('.',','))
assert len(rows)==19
t='''# Digitone II · HW144
Тестовая сборка на основе OS 1.11. Перед установкой сохрани текущий проект и сделай резервную копию важных данных. При первом запуске убавь громкость мониторинга.

## BUS

В MACHINE SEL выбери BUS и открой выбор входов на SYN. Отметь дорожки группы. Для постоянной стереошины оставь её дорожку без нотных тригов. Звук проходит через BUS сразу, в том числе при 16 занятых голосах синтезаторов.

В одном паттерне можно использовать до четырёх BUS, считая и шины с тригами. При попытке установить пятую появится **BUS LIMIT / 4 PER PATTERN**. Чтобы освободить место, замени одну из четырёх машин. При чтении старого кита с превышением лимита групповой маршрутизатор берёт первые четыре BUS по номеру трека. Остальные назначения остаются в данных кита. Если убрать одну из первых четырёх шин, в работу вступит следующая по номеру трека.

| Режим | Занято дорожек на BUS | Занято голосов | Управление |
|---|---:|---:|---|
| THRU | 1 | 0 | Постоянная стереосумма. GAIN, WIDTH, уровень, панорама, мьют и инсерт |
| GATED | 1 | 2 | Нотные триги, штатная огибающая и голосовой тракт. Для стереопары нужны свободные голоса |

### Пример с барабанами

Пусть на T1 играет бочка, на T2 снейр, на T3 хэт. Поставь BUS на T12, отметь T1, T2 и T3 как входы. Для сравнения оставь посылы этих дорожек на нуле. Выбор режима автоматический. Он зависит от нотных тригов в пределах активной длины самой T12. Триги на T1–T3 определяют только рисунок барабанов.

* **Постоянная группа.** Оставь T12 без нотных тригов и включи COMP на ней. Ты услышишь всю партию через общий компрессор. Никаких шагов на T12 для этого ставить не нужно.
* **Ритмическая нарезка группы.** Поставь на T12 нотные триги на шагах 1 и 9. Выбери AMP ADSR, короткую атаку и релиз, высокий сустейн и длину ноты в два шага. Группа прозвучит в начале первой и третьей долей. На остальных шагах барабаны продолжат играть внутри группы, но её выход закроется. Если во время открытого окна на входах тишина, BUS сам звука не создаст.
* **Возврат к постоянной группе.** Удали оба нотных трига на T12. Если останется хотя бы один в активной части дорожки, она сохранит GATED на весь цикл. Одиночный шаг с блокировкой параметра без ноты сам по себе GATED не включает.

### Уровни и маршрутизация

После суммирования прямой сигнал выбранных входов на MAIN убирается один раз. Если один источник отправлен в несколько BUS, звучит сумма возвратов. Четыре одинаковых параллельных возврата на единичном усилении могут прибавить около 12 дБ. Уменьши GAIN при параллельной обработке. Вложенные шины и MIDI исключены из списка входов. STRING и LOGIC доступны.

### Границы режима THRU

- На BUS можно выбрать один из штатных для этой сборки инсертов, включая COMP со связанным стереодетектором. Pulse Gate регулирует выходной уровень. Новые состояния шины хранятся отдельно от голосов.
- У FORMANT, DUAL PEAK и ACID LP на шине работают статические частотные параметры с отдельными состояниями для L и R. Для остальных типов FLTR здесь работает упрощённый ФНЧ с регулировкой частоты. Полный тракт этих фильтров, модуляции и огибающие доступны в GATED.
- Шина берёт сигнал после голосовых посылов. Посылы источников сохраняются, отдельных посылов с выхода THRU в этой сборке нет. Из AMP действуют уровень и панорама. Полной автоматизации через p-lock и LFO у постоянного возврата нет. Назначение Envelope Follower на саму шину THRU в проверенном сценарии не меняло звук.
- При переходе в GATED сохраняется зависимость от свободных голосов. Если нужен непрерывный звук всей группы, оставь BUS без нотных тригов.
- Лимит по CPU остаётся в силе. При использовании нескольких тяжёлых эффектов и параллельных групп контролируй пиковую нагрузку.

## Проверка на приборе

1. На копии паттерна назначь T13–T16 на BUS. Проверь предупреждение при выборе BUS на T12. Прежняя машина на T12 должна остаться.
2. Оставь один BUS, одну группу и BYPASS. Поставь GAIN 0 дБ и WIDTH в центр. Проверь левый и правый каналы, затем моно на минимуме WIDTH.
3. Подними число одновременных нот до 16. Включи COMP на BUS и проверь, что при смене аккордов группа продолжает звучать. Для проверки параллельной обработки сначала уменьши уровни возвратов.
4. Для сравнения поставь нотный триг на дорожку BUS. Удали его, чтобы вернуться в THRU. Перед сохранением проверь уровни и баланс эффектов.

Сборка проверена в эмуляторе. Физический прибор с ней пока не проверялся. Файл для установки — `DN2-HW144-OS1.11.syx`.
'''
(out/'README-RU.md').write_text(t)
u='''# Проверки HW144

Время блока рассчитано в эмуляторе SHARC с учётом обращений к L2 и внешней памяти. Для 32 отсчётов при 48 кГц один блок занимает около 0,667 мс. Значения относятся к полному блоку в конкретном тесте. Они не измеряют время отдельного осциллятора и не гарантируют такой же пик на приборе.

## Параллельные группы

Во всех строках играют 16 голосов OP-4, распределённых по 12 трекам. У каждого источника включены ACID LP и WAVEFOLD. На четырёх BUS включены ACID LP и COMP. Группы меняются во время воспроизведения. В таблице среднее за блоки 20–52 и максимум за все 72 блока.

| Маршрутизация | Среднее, % | Пик, % |
|---|---:|---:|
| Четыре группы по три источника без пересечений | 90,68 | 93,68 |
| Все четыре используют одни и те же 12 входов | 90,75 | 93,74 |
| Частичное пересечение и два одинаковых набора | 91,22 | 94,22 |
| Четыре разных набора по 11 из 12 входов | 91,66 | 94,66 |

Пропусков в этих прогонах не было. В последней строке запас до 95% составляет всего 0,34 процентного пункта. Сценарий с таким количеством OP-4 создан подачей кадров прямо на DSP, без выбора машин через меню и проверки веса кита. Это проверка вычислительного запаса.

## Сравнение с HW143

В 39 сценариях без BUS отсчёты внутреннего стереовыхода попарно совпали. Проверены 19 генераторов, десять номеров FLTR на WEST, семь инсертов на WEST и три тяжёлые комбинации. Для каждой строки использованы 44 блока. Среднее рассчитано начиная с девятого блока, пик учитывает и запуск. Аналоговый выход, отдельные USB-каналы и качество реальных пресетов этим тестом не проверялись.

| 16 голосов | HW143 среднее, % | HW144 среднее, % | HW144 пик, % |
|---|---:|---:|---:|
'''+ '\n'.join(rows)+'''

Пик на OP‑4 с ACID LP и WAVEFOLD снизился с 94,30% до 91,41%. Общий обход пустых инсертов экономит около 0,08 процентного пункта. На некоторых активных инсертах добавилось до 0,07 пункта. Полные значения и контрольные суммы отсчётов собраны в DSP.csv.

## Контроль

- Включение и отключение одной нейтральной шины дали нулевую разницу с прямым выходом на всех 72 блоках. Проверены усиление от −24 до +12 дБ, моно, раздельные каналы, мьют, Pulse Gate, компрессия и переключение THRU / GATED / THRU.
- MACHINE SEL отклонил пятую шину на всех 12 остальных треках. Содержимое звуков не изменилось. При чтении кита с шестью BUS подтверждён общий предел для THRU и GATED.
- 64 тестовых семпла TWIN и 75 таблиц CYCLE прошли через виртуальный обмен одновременно с пакетами четырёх BUS. Сверка PCM прошла без расхождений. В тесте чтения нет записей на виртуальный +Drive. В этом прогоне на общий канал обмена пришлось 32 200 пакетов данных и 10 790 пакетов управления BUS. Это тест канала передачи, время загрузки прибора по нему оценивать нельзя.
- Проверены 2808 шагов энкодеров, сохранение и загрузка 160 звуков, p-lock для STRING и LOGIC. Сверены таблицы весов, CPU Guard и лимит 352 000.
- Пакет прошёл 21 проверку целостности. ColdFire прошёл два холодных запуска с разной начальной памятью. SHARC загрузился из собранного SysEx. После автоматического старта аудио проверены 128 полных блоков.

SHA-256 SysEx `'''+digest+'''`

SHA-256 SHARC `'''+dsp+'''`
'''
if 'publish' not in sys.argv:print('Draft files ready');sys.exit(0)
passed('cold-zero',digest,'UI boot PASS','snapshot')
passed('cold-128',digest,'UI boot PASS')
passed('dsp',digest,dsp,'SHARC boot from packed candidate PASS')
passed('automatic',digest,'Task 6 -> 128 IRQ -> 128 SHARC full frames PASS','startup packet match 128/128 identical')
passed('verifiedboot144','SHARC boot from packed candidate PASS')
(out/'CHECKS-RU.md').write_text(u)
for f in [file,'SHA256SUMS']:shutil.copy2(here/'stage'/f,out/f)
logs=['cold-zero','cold-128','dsp','automatic','package','ref144','new144','delta144','motion144','different144','audit144','gate144','pulsecheck144','sources144','followcheck144','bank144','suite144','moretests144','cfcheck144']
with ZipFile(out/'checks.zip','w',ZIP_DEFLATED)as z:
 for q in logs:z.write(here/(q+'.log'),q+'.log')
with ZipFile(out/'DN2-HW144.zip','w',ZIP_DEFLATED)as z:
 for q in [file,'SHA256SUMS','README-RU.md','CHECKS-RU.md','DSP.csv','checks.zip']:z.write(out/q,q)
for archive in ('DN2-HW144.zip','checks.zip'):
 with ZipFile(out/archive,'r') as z:
  assert z.testzip() is None
  if file in z.namelist():assert sha256(z.read(file)).hexdigest()==digest
target=here.parents[2]/'builds'/'HW144'
assert not target.exists()
shutil.copytree(out,target)
print(target,digest)
