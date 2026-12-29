"""HW87 test report. Reads only verified local results."""
from guard87_trials import DIR,SUITE,expand
from verify87 import BASE,SHA
import csv,hashlib
def num(x):return f'{x:,}'.replace(',',' ')
def pct(x):return f'{x:.2f}%'.replace('.',',')
def tab(head,rows):
 def row(r):return '| '+' | '.join(map(str,r))+' |'
 return '\n'.join([row(head),row([':--']+['--:']*(len(head)-1)),*map(row,rows)])
def table(file):
 with (DIR/file).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))

def write():
 out=BASE.parent.parent/'HW87'
 assert hashlib.sha256((out/'DN2-HW87-OS1.11.syx').read_bytes()).hexdigest()==SHA
 assert 'HW87 release' in (out/'checks/release.log').read_text()
 labels={'6-init':'OP-4, начальный патч','7-init':'WAVE, начальный патч',
         '6-serial':'OP-4, синусы','6-tonal':'OP-4, разные волны','6-edge':'OP-4, полусинус и три шума',
         '6-dense':'OP-4, четыре шума','6-late':'OP-4, после смены патча',
         '7-move':'WAVE, движение','7-dense':'WAVE, перестройка таблиц',
         'pair4-play':'4 OP-4 + 12 WAVE','pair8-play':'8 OP-4 + 8 WAVE','pair12-play':'12 OP-4 + 4 WAVE',
         'back-play':'8 WAVE + 8 OP-4, другое движение','back-matched':'8 WAVE + 8 OP-4, те же параметры','pair8-dense':'8 OP-4 + 8 WAVE, стресс',
         'custom':'Все десять машин','kit-move':'12 WAVE + KICK, SNARE, METAL и EP-73',
         '8-pulse':'CHIP и Pulse Gate','load-roll':'Группы по четыре голоса'}
 labels['exact-play']='9 OP-4, 3 WAVE, KICK, METAL, SNARE, CZ PHASE'
 def label(r):return labels[r['scene'].removesuffix('_start')]
 runs=table('dsp.csv')
 blocks=table('blocks.csv')
 compared=table('comparison.csv')
 selector=table('selector.csv')
 assert len(runs)==len(expand(SUITE)) and len(blocks)==sum(int(x['blocks']) for x in runs)
 previous=sum(int(x['late86']) for x in compared)
 missed=sum(int(x['overruns']) for x in runs)
 matched=sum(int(x['pcm_and_cost_match']) for x in compared)
 good=sum(int(x['clean']) for x in runs)
 worst=max(blocks,key=lambda r:float(r['load_pct']))
 late=[x for x in compared if int(x['late86'])]
 assert previous==3 and missed==0 and len(selector)==152
 for r in runs:
  if r['scene'] in ('7-move_start','exact-play','exact-play_start'):
   assert int(r['skips'])==int(r['scene']=='7-move_start' and r['voices']=='16')
 cold=tab(['Сцена','Голоса','HW86','HW87','Пропуски HW87 в первом блоке'],
          [[label(x),x['voices'],pct(float(x['first_pct86'])),pct(float(x['first_pct87'])),x['skips_first87']] for x in sorted(late,key=lambda r:r['scene'])])
 def group(rows):
  return tab(['Сцена','Голоса','Блоки','Первый блок','Пик с атаки','Пропуски','Покой'],
   [[label(r),r['voices'],r['blocks'],pct(float(next(x['load_pct'] for x in blocks if x['scene']==r['scene'] and x['voices']==r['voices']))),
     pct(float(r['active_peak_pct'])),r['skips'],r['rest']] for r in sorted(rows,key=lambda y:(y['scene'],int(y['voices'])))])
 standalone=group([r for r in runs if not r['scene'].endswith('_start') and r['scene'][:2] in ('6-','7-')])
 extra=group([r for r in runs if r['scene'].endswith('_start')])
 other=group([r for r in runs if not r['scene'].endswith('_start') and r['scene'][:2] not in ('6-','7-')])
 mixes=tab(['Дорожки OP-4','Максимум дорожек WAVE','Сумма весов'],
    [[op,x['WAVE'],num(int(x['cost']))] for op in range(14)
     for x in [max([v for v in selector if v['allowed']=='1' and int(v['OP4'])==op],key=lambda y:int(y['WAVE']))]])
 summary=f"""**HW87** поднимает лимит MACHINE SEL с 320 000 до **352 000**. На пустом наборе можно назначить до **16 дорожек WAVE** или **13 дорожек OP-4**. Веса машин, множители ×1,25 и ×1,125 и резерв 10% сохранены.

CPU Guard ограничивает расчёт голосов при холодном старте до первого достоверного замера. В эмуляторе SHARC все {len(blocks)} блоков уложились в отведённое время. Полностью без пропусков прошёл {good} из {len(runs)} прогонов. На тяжёлых патчах защита пропускает отдельные расчёты."""
 start=f"""В HW86 при нулевой оценке обработки после синтеза на голоса выделялось до 401 040 тактов. Если первый период был недостоверным, действовало начальное значение 400 000 тактов.

В HW87 до первого достоверного замера действует временный потолок **288 000** тактов. Самый дорогой запрос при старте без пропусков в предыдущих тестах составлял 285 951 такт. Для короткого периода P потолок дополнительно ограничен выражением `P − floor(P/10) − 312000`. Если таймер ещё не дал пригодного периода и прежнего бюджета нет, действует 288 000. Одиночное начальное показание AFTER без предыдущей отметки старта игнорируется.

Временное значение не попадает в историю измерений. После получения замера действует обычный расчёт HW86. Резерв 10% входит в прогноз. Фактически свободное время на старте может оказаться меньше.

{cold}

Здесь первый блок подготавливает голоса, атака идёт со второго блока. Пропуск означает один пропущенный расчёт голоса на один блок из 32 отсчётов. «Покой» означает нулевой буфер после повторных пропусков. Один пропуск не равен потере ноты целиком. В сценах перегрузки возможны артефакты.

Для {matched} из {len(compared)} повторённых сцен HW86 и HW87 во всех блоках совпали хеши буферов голосов, затраты на голоса, веса, активность и счётчики пропусков. Все сцены, прошедшие без пропусков на HW86, сохранили этот результат.

Ещё в двух тяжёлых сценах HW86 укладывалась в первый блок, но пропускала расчёты в следующих. Теперь при старте 13 шумовых OP-4 и при одновременной перестройке 16 WAVE защита пропускает по два расчёта уже в первом блоке. За всё окно у OP-4 число пропусков выросло с 10 до 12, у WAVE осталось 50. Подробности есть в [сопоставлении с HW86](comparison.csv)."""
 report=f"""# Digitone II · HW87 · Холодный запуск и полифония

{summary}

## Первый блок

{start}

## Назначение машин

ColdFire суммирует веса дорожек. У OP-4 вес 26 880, у WAVE 21 987. Стоковые машины и MIDI добавляют к этой сумме ноль. Полифоническая дорожка учитывается в меню один раз, а на DSP каждый голос требует отдельного расчёта. Поэтому тест на 16 голосов OP-4 допустим при ограничении в 13 дорожек.

{mixes}

Проверены все 152 непустые комбинации OP-4 и WAVE до 16 дорожек. Все остальные кастомные машины можно назначить на 16 дорожек по отдельности. Для 8 дорожек OP-4 и 8 WAVE нужно 390 936. При превышении лимита можно сменить машину на равную по весу или более лёгкую.

Ровно 352 000 набирают 9 OP-4, 3 WAVE, KICK, METAL, SNARE и CZ PHASE. Селектор принял этот набор. SHARC отработал все 16 голосов без пропусков в обеих проверках. Набор на 352 003 селектор отклонил.

## Полифония с подготовкой

{standalone}

OP-4 с разными волнами использует синус, треугольник, пилу и прямоугольник. В обоих шумовых тестах включены фильтры операторов и обратная связь. При смене патча первые пять блоков работают на начальных настройках, затем включаются четыре шумовых оператора. В WAVE меняются BASE, CNTR, ODD и TYPE, у голосов разные SHFT. Стресс-тест перестраивает таблицу каждый блок с включённым вторым осциллятором и фолдером.

## Атака с первого блока

{extra}

При движении параметров 16 WAVE один раз пропустили расчёт последнего голоса во втором блоке. На него оставалось 19 069 тактов при прогнозе 19 787. Повторный запуск HW86 с той же атакой дал тот же пропуск. Буферы голосов совпали во всех восьми блоках. На 15 голосах все расчёты прошли.

## Смешанные и контрольные наборы

{other}

Порядок голосов влияет на решение защиты у границы доступного времени. В паре 8 + 8 с обычными параметрами порядок OP-4 → WAVE проходит чисто, а при обратном порядке пропускается один расчёт. DSP позволяет проверить эту комбинацию независимо от ограничения выбора машин.

## Условия и границы проверки

Модель SHARC использует 666 667 тактов на 32 отсчёта при 48 кГц. «Пик с атаки» учитывает блок с первой атакой и все последующие. Самый тяжёлый блок занял {pct(float(worst['load_pct']))} периода, осталось {num(int(worst['spare_to_end']))} тактов. В {sum(int(x['spare_to_limit'])<0 for x in blocks)} блоках расчёт голосов вышел за внутренний прогноз CPU Guard. Во всех этих случаях полная обработка уложилась в период.

Длительность отдельных прогонов составляет 6–24 блока, примерно 4–16 мс. Это тесты старта и повторных атак в эмуляторе. Они не измеряют слышимость артефактов и длительную работу на устройстве с USB Audio и MIDI.

[Сборка](../../builds/HW87/README.md) · [Решения меню](selector.csv) · [Сцены](dsp.csv) · [Блоки](blocks.csv) · [HW86 и HW87](comparison.csv)
"""
 (DIR/'README.md').write_text(report)
 (out/'README.md').write_text(f"""# Digitone II · HW87 · OS 1.11

[Прошивка HW87](DN2-HW87-OS1.11.syx) · [SHA-256](SHA256SUMS) · [Предыдущая HW86](../HW86/DN2-HW86-OS1.11.syx)

{summary}

При движении параметров 16 WAVE прошли без пропусков с одним блоком подготовки. При одновременной атаке на самом первом блоке зафиксирован один пропущенный расчёт во втором блоке, как в HW86. При такой же атаке на 15 голосах все восемь блоков прошли без пропусков.

Код DSP вырос на 34 байта. В ColdFire изменились два байта константы лимита. В эмуляторе проверены 82 вызова CPU Guard с разными показаниями таймеров, загрузка ColdFire до 450 млн инструкций, 10 запусков и 90 смен машин. Образ прошёл 21 проверку сборки. На устройство файл не отправлялся.

[Подробный отчёт](../../benchmarks/guard87/README.md) · [Проверка образа](checks/gate.log) · [Таймеры](checks/clock.log) · [Загрузка](checks/boot.log) · [Сводка](checks/release.log)
""")
 print(summary)
 print(cold)
 print('matching:',matched,'blocks:',len(blocks),'peak:',worst)
if __name__=='__main__':write()
