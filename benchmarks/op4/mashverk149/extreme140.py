from pathlib import Path
import inspect
s=Path(__file__).with_name('pitch140.py').read_text()
exec(s.split(' return hz')[0].split('base=probe')[0].replace('expected=220','expected=27.5').split('for k in range(3):')[0])
exec(inspect.getsource(block).replace('note=57','note=21'))
x=new();put(x,0,tone());j=0
probe(0,0,64)
print('PASS SUB +64')
