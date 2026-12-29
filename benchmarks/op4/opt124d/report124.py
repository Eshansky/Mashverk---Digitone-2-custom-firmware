"""Produce the release record from the candidate's own emulator outputs."""
import gzip,hashlib,re,pathlib,sys,shutil,csv,os,tempfile
from candidate124 import p,syx,dsp,load
from dnfw.image import bootstream as bs
target=p.parents[2]/'builds/HW124'
prev=target.parent/'HW123/DN2-HW123-OS1.11.syx'
sha=lambda b:hashlib.sha256(b).hexdigest()
expected='4d9a8cd59c2e1192525975e73e36b87c8e9725a9ba797bba717bd7f93121ba45'
assert __debug__ and sha(syx.read_bytes())==expected
assert sha(prev.read_bytes())=='58e5bbb1d7491faaa73b6c6ef51e0309a9c7d49b6ecbfb13dbf8cf41684551b7'
old=load(prev.read_bytes()).container
current=load(syx.read_bytes()).container
assert current.find(7).unpack()==dsp==(p/'final7.bin').read_bytes()
assert len(dsp)==1007698 and sha(dsp)=='3cd30d43a1586cb27ed2351ad21a92aabda5a1301c52aa33281d5b90f8a232e1'
assert all(current.find(n)==old.find(n) for n in (2,3,4,5,8))
assert (p/'cf.bin').read_bytes()==current.find(3).unpack()
assert gzip.decompress((p/'final.snap.gz').read_bytes())==gzip.decompress((p/'pack.snap.gz').read_bytes())
log=lambda k:(p/(k+'.log')).read_text()
tests={'package':'(21/21)','dsp':'SHARC boot from packed candidate PASS','operator':'PASS','atlas':'ATLAS 12/12 exact PASS',
'bank':'24 runs 16 lanes worst','matching':'PASS','kit':'PASS','signals4':'SHARC impulse and waveform checks PASS','silence':'192 blocks including whole voice state bit exact PASS',
'edges':'2120 blocks 2 ring buffers 131072 words and output exact PASS','more':'rendered 16','extreme':'rendered 16','soak':'zero skips and overruns'}
def validate(tests):
 for k,v in tests.items():
  s=log(k)
  assert v in s and expected in s and 'Traceback' not in s,(k,s[-125:])
validate(tests)
assert log('operator').count('bit exact')==10
assert 'Reverse and Dub shared capture isolation PASS' in log('signals4') and '768 frames PASS' in log('signals4')
assert '312 states, writes, audio exact PASS' in log('edges')
assert '87.16 skips 0 blown 0 rendered 16' in log('signals4')
assert 'max [83.94 79.97] identical' in log('kit')
assert 'peak 90.864' in log('soak') and '3200 avg 85.059' in log('soak')
main={}
for line in log('matching').splitlines():
 m=re.fullmatch(r'n= *(\d+) m=(\d) k= *(\d+) move=(\d) mean=([.\d]+)/([.\d]+) peak=([.\d]+)/([.\d]+) after0=([.\d]+)/([.\d]+) blocks=(\d+) peakblock=(\d+) exact (\w+)',line)
 if m:
  n,e,f,v=map(int,m.groups()[:4])
  a,b,c,d,g,h=map(float,m.groups()[4:10])
  assert d<95 and b<a and d<c and h<g,(n,e,f,v)
  main[n,e,f,v]=(a,b,c,d,g,h)
assert len(main)==30 and main[16,7,10,0][:4]==(86.47,78.47,97.10,87.16)
bank=re.findall(r'^(O\d\d .+?) insert ([67]) peak ([.\d]+) mean ([.\d]+) block (\d+)',log('bank'),re.M)
assert len(bank)==24 and max(float(row[2]) for row in bank)==93.528
stress=[]
for name,count in [('more',16),('extreme',18)]:
 rows=re.findall(r'^n (\d+) (\w+) (\w+) m (\d+) 10 peak ([.\d]+).*?rendered (\d+) skip (\d+) blown (\d+)',log(name),re.M)
 assert len(rows)==count and all(n==r and s==b=='0' for n,t,v,m,a,r,s,b in rows)
 stress.extend(float(row[4])for row in rows)
assert max(stress)==93.65
def fmt(x,k=2):return f'{x:.{k}f}'.replace('.',',')+'%'
def table():
 rows=[]
 for m,ins in [(7,'DUB ECHO'),(6,'WAVEFOLD'),(0,'BYPASS')]:
  for k,ft in [(10,'ACID LP'),(9,'DUAL PEAK'),(8,'FORMANT'),(0,'Multi-Mode')]:
   a,b,c,d,g,h=main[16,m,k,0]
   rows.append(f'| {ins} | {ft} | {fmt(a)} | {fmt(b)} | {fmt(c)} | {fmt(d)} | {fmt(h)} |')
 return '\n'.join(rows)
def preset_table():
 r={}
 for name,m,peak,avg,j in bank:r.setdefault(name,{})[int(m)]=fmt(float(peak),3)
 assert len(r)==12
 return '\n'.join(f'| {name} | {v[7]} | {v[6]} |' for name,v in sorted(r.items()))
doc=f"""# Digitone II · HW124 · OS 1.11

Сборка для проверки на приборе. Порог для тестов в эмуляторе SHARC — 95% времени аудиоблока. Максимум в проведённых тестах HW124 — **93,65%**. До выбранного порога остаётся 1,35 процентного пункта. Влияние USB, MIDI, других патчей и фоновых задач на конкретном приборе требует отдельной проверки.

## Нагрузка

Тест OP-4 занимает 16 дорожек по одному голосу. Все дорожки получают один тип фильтра и один тип инсерта. На каждой сборке воспроизводятся одинаковые команды. Один блок содержит 32 отсчёта. Модель учитывает время исполнения и обращения к DDR и L2. В таблице приведены среднее по последним 40 блокам из 80, максимум за все 80 блоков и максимум HW124 после первого блока.

| Инсерт | Фильтр | Среднее HW123 | Среднее HW124 | Пик HW123 | Пик HW124 | После старта HW124 |
|---|---|---:|---:|---:|---:|---:|
{table()}

При 8 голосах OP-4 с DUB ECHO и ACID LP среднее снизилось с 65,65% до 61,65%. При 16 голосах и изменениях TIME, резонанса и повторных запусках на протяжении 512 блоков среднее составило 78,59%, пик 87,16%. В смешанном ките из 16 дорожек за 768 блоков среднее снизилось с 77,80% до 74,33%, пик с 83,94% до 79,97%.

## Стресс-тесты

- Одновременная смена алгоритмов, волн и настроек операторов на 16 дорожках с ACID LP дала пик 93,65% с WAVEFOLD и 92,84% с DUB ECHO при смене TIME.
- На патче с четырьмя генераторами розового шума на голос максимум составил 93,00% с WAVEFOLD и 92,39% с DUB ECHO.
- В тесте с разными тембрами ATLAS и постоянно меняющимися TIME и частотой фильтра все 16 голосов отработали 3 200 блоков. Среднее 85,06%, пик 90,86%. Буфер эха прошёл полный оборот.

## Банк ATLAS

Каждый пресет проверен отдельно на четырёх нотах с его исходными настройками. В сравнении с HW123 побитно совпали выход и состояние голосов. Для следующей таблицы из каждого пресета взят тембр OP-4. На 16 дорожках одновременно включены тестовые настройки ACID LP и указанного инсерта. Показан пик по 96 блокам.

| Тембр | DUB ECHO | WAVEFOLD |
|---|---:|---:|
{preset_table()}

## Изменения в DSP

- OP-4 совмещает вычисления и чтение данных, исключает лишние операции при нулевых FM и обратной связи, сохраняет фазу, порядок генерации шума и историю операторов.
- DUB ECHO последовательно читает готовые участки задержки. При смене TIME работают две позиции чтения. На границе кольца и при неполном заполнении обрабатываются только доступные данные.
- WAVEFOLD вычисляет постоянную поправку симметрии один раз на блок. FORMANT, DUAL PEAK и ACID LP используют регистры для повторяющихся коэффициентов и аппаратные циклы SHARC.
- ACID LP пропускает обработку нулевого блока только при побитовом нуле всех 32 входных отсчётов и всех четырёх состояний фильтра. Огибающая и коэффициенты продолжают обновляться. Порога отсечения тихих сигналов нет.

## Контроль

- Аудио сверено побитно в 30 парных тестах фильтров и инсертов и 10 наборах тестовых параметров OP-4. Проверены по отдельности каждый из 32 отсчётов блока и затухание каждой ступени ACID LP.
- Для DUB ECHO проверены 312 сочетаний позиций, затем 2 120 непрерывных блоков. Совпали аудио и все 131 072 слова двух линий задержки. Проверено переключение между REVERSE и DUB ECHO.
- Пройдены две холодные загрузки ColdFire с разным начальным содержимым памяти, запуск SHARC из файла прошивки, автоматический запуск звука и 128 последовательных аудиоблоков. Проверка целостности прошла 21 из 21.
- Загрузчик, обновлятор, основная программа ColdFire, таблицы весов, CPU Guard и лимит 352 000 сохранены. Секция DSP занимает 1 007 698 байт. До предела секции остаётся 40 877 байт. Запас приёмного буфера USB составляет 137 651 байт.

## Проверка на приборе

Перед установкой сохрани текущий проект и сделай резервную копию важных данных. Для сравнения используй одинаковую громкость и паттерн. Проверь первый запуск, повторные ноты и вращение TIME с обычным подключением USB или MIDI. При пиках у 95% сократи число одновременно активных голосов. Измерения в эмуляторе не гарантируют отсутствие треска на устройстве.

Файл `{syx.name}`

SHA-256 `{expected}`
"""
(p/'README-RU.md').write_text(doc)
print('DSP report PASS',len(main),len(bank),len(stress),flush=True)
if not {'--check-boot','--publish'}.intersection(sys.argv):sys.exit()
boot={'cold-124':'UI boot PASS','cold-zero':'UI boot PASS','automatic':'Task 6 -> 128 IRQ -> 128 SHARC full frames PASS'}
validate(boot)
assert 'startup packet match 128/128 identical' in log('automatic')
assert (p/'app-frames.bin').read_bytes()==(p.parent/'machines123/app-frames.bin').read_bytes()
print('ColdFire, SHARC and automatic audio startup verified')
if '--publish' not in sys.argv:sys.exit()
assert not target.exists()
temp=pathlib.Path(tempfile.mkdtemp(prefix='.new124-',dir=target.parent))
for file in (syx,syx.parent/'SHA256SUMS',p/'README-RU.md'):shutil.copy2(file,temp/file.name)
(temp/'checks').mkdir()
for k in {**tests,**boot}:
 s=log(k).replace(str(p.parent.parent.parent.parent),'[workspace]').replace(str(p.parent),'[lab]')
 (temp/'checks'/(k+'.log')).write_text(s)
assert sha((temp/syx.name).read_bytes())==expected
temp.rename(target)
print('Published',target,expected)
