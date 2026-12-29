from pathlib import Path
import types,sys,struct,json,hashlib
from unicorn import UC_HOOK_CODE
y=Path(__file__).resolve().parent
file=y/'stage/DN2-HW113a-OS1.11.syx'
cf=types.ModuleType('op4_coldfire')
src=Path('scripts/op4_coldfire.py').read_text().replace('../benchmarks/op4/hw41/',str(y/'cf/hw41')+'/')
if file.exists():
 src=src.replace('../builds/OP4-HW74-candidate.syx',str(file))
else:
 src=src.replace('../builds/OP4-HW74-candidate.syx','../builds/HW96/DN2-HW96-OS1.11.syx').replace('platform.split(fw.container.find(3).unpack())',f"platform.split(Path({str(y/'cf/cf.bin')!r}).read_bytes())")
exec(src,cf.__dict__)
sys.modules['op4_coldfire']=cf
from op4_coldfire import *
if file.exists():assert fw.container.find(3).unpack()==(y/'cf/cf.bin').read_bytes()
def ext(a,k):return call(env['ext_get'],a,k)&65535
def row(a):return [ext(a,k) for k in range(20)]
