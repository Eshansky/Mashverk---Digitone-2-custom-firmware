from pathlib import Path
exec(Path(__file__).with_name('filters_ui.py').read_text().split('from fx100 import filters')[0])
print('base',page(1),ids())
for a,n in [(0x401fcf20,100),(0x401fd0b0,107)]:print(hex(a),[rd(a+i*4) for i in range(n)])
