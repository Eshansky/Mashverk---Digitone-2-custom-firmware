import lpg_cf,control72;print(lpg_cf.__file__,control72.__file__)
import op4_cf,hw21_weights
from pathlib import Path
import sys,hashlib,struct,json
y=Path(__file__).resolve().parent
src=Path('scripts/cf95.py').read_text().replace('op4/hw95a','op4/mashverk149/'+('base' if 'base' in sys.argv else 'cf')).replace('HW95a CF','CF')
if 'base' not in sys.argv:
 import mod22,insert_ui
 insert_ui.setup(mod22,y)
 import pages69
 orig=pages69.extend
 def gate_extend(t,edit):
  orig(t,edit)
  f=t/'pulse69.inc'
  if (y/'pulse102.inc').exists():
   assert f.read_bytes()==Path('scripts/pulse69.inc').read_bytes()
   f.write_bytes((y/'pulse102.inc').read_bytes())
 pages69.extend=gate_extend
 import mod105
 mod105.setup(mod22,y,pages69)
 import mod136;mod136.install(mod22,pages69,y)
 import plock146;plock146.panel146(pages69)
exec(compile(src,'scripts/cf95.py','exec'))
if 'base' in sys.argv:assert (out/'cf.bin').read_bytes()==Path('../benchmarks/op4/hw96/cf.bin').read_bytes()
