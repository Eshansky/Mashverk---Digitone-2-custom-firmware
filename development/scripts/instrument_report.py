"""Generate the Russian summary from successful A/B runs."""
from pathlib import Path
import json
from dnfw.md.machines import ORDER
from dnfw.mnm.machines import NAMES
out=Path('../benchmarks')
def read(name):
    return json.loads((out/(name+'.json')).read_text())

meta=read('instrument')
rows=read('instrument-all')
chain=read('instrument-chain')
assert set(rows)==(set(ORDER)|set(NAMES))-{'VO-6'}
assert all(rows[k]==v for k,v in read('instrument-tests').items()) if (out/'instrument-tests.json').exists() else True
assert chain['track_buffers_bit_exact'] and chain['voice_state_equal']
def percent(a,b):
    return f'{100*(a-b)/a:.2f}%'.replace('.',',')
a,b=chain['reference'],chain['synth']
silent=[k for k,v in rows.items() if not v['peak']]
text=f"""# Экспериментальная версия без VO-6

Исходный вариант для всех сравнений — LINK 1.09 с уже отключённой обработкой сэмплеров и рекордера. Файлы instrument-section3.bin и instrument-section7.bin предназначены для локальной лаборатории. Это отдельные секции без установщика.

## Выбор машин и работа старых партий

В таблице MACHINE SEL остались типы {', '.join(map(str,meta['menu_ids']))}. Нумерация сохранена. Тип 16 больше не запускает синтез. Проверена тишина на трёх блоках из чистого состояния. Меню проверено чтением двоичных данных, без визуальной проверки интерфейса или загрузки проекта на железе. Для старых партий VO-6 потребуется выбрать другой звук. Справочные имена, общие таблицы и исходный код для эталонной сборки сохранены.

## Ресурсы DSP

Из программы SHARC удалено {meta['removed_bytes']} байт кода VO-6 после учёта переходов. Новые циклы занимают {meta['used_bytes']} байт внутри освободившегося места. Осталось {meta['removed_bytes']-meta['used_bytes']} байт в нескольких областях. Размер зарезервированной области L2 и общий размер секции не менялись.

В общем цикле поиска максимума счётчик хранится в регистре, ноль загружается один раз. Для DDRW, DENS, TRX-BD, PI-SD и PI-RS дополнительно изменены внутренние циклы. Считаются выполненные инструкции в эмуляторе. Такты процессора, загрузка DSP на устройстве и предельная полифония не измерялись.

## Тест DPRO-DENS через обработку треков

За восемь блоков с одной нотой счётчик изменился с {a} до {b}, экономия {percent(a,b)}. Все 16 буферов и проверяемые слова состояния голоса совпали побитово.

## Сравнение отдельных голосов

На каждую машину подана одна нота MIDI 60 с исходными настройками. Пять блоков по 32 отсчёта, около 3,33 мс, от wr_perc до wr_ping. В каждой паре совпали слова выходного буфера, 1024 байта состояния MD и 128 байт слота PERC. Для проверки использованы внутренние буферы до общей обработки. Полные ноты, хвосты, смена машин и нагрузка от аккордов требуют отдельных проверок.

Нулевой сигнал в коротком тесте у машин — {', '.join(silent) or 'нет'}. По нулевому сигналу нельзя судить о звучании.

| Машина | До | После | Сэкономлено инструкций | Снижение |
|---|---:|---:|---:|---:|
"""
for name,row in sorted(rows.items(),key=lambda item:-item[1]['after']):
    a,b=row['before'],row['after']
    text+=f'| {name} | {a} | {b} | {a-b} | {percent(a,b)} |\n'
(out/'INSTRUMENT.md').write_text(text)
print('Tested',len(rows),'silent',silent)
