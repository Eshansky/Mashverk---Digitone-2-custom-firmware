"""Use UI RAM from this HW105 cold run, symbol map of identical CPU payload."""
from pathlib import Path
import sys,os,shutil
from release97 import CANDIDATE, OUT, BASE, load
root=Path(__file__).resolve().parent
fresh=root/'fresh'
assert load(CANDIDATE.read_bytes()).container.find(3) .unpack()==(OUT/'cf.bin').read_bytes()
for key in ('symbols.json','env.json'):
 assert (OUT/'hw41'/key).is_file()
 shutil.copyfile(OUT/'hw41'/key,fresh/key)
for file in ('40290000','42430000','42c60000','44500000','44640000'):
 print('UI segment',file,'same as HW95a',(fresh/(file+'.bin')).read_bytes()==(root.parent/'hw95a-recheck/fresh'/(file+'.bin')).read_bytes())
def patch(s):
 return s.replace('op4/hw41/','op4/insert105/fresh/').replace('../builds/OP4-HW74-candidate.syx',str(CANDIDATE)).replace('../builds/HW74/checks',str(root))
import types as _types
os.environ['AUDIT']='105'
def install(name,code):
 mod=_types.ModuleType(name);sys.modules[name]=mod;exec(code,mod.__dict__);return mod
def src(name):return patch(Path('scripts/'+name+'.py').read_text())
cf=install('op4_coldfire',src('op4_coldfire'))
ip=install('inspect71',src('inspect71').replace('0x42430000,','0x42c60000,0x42430000,'))
s=src('routes72')
s=s[:s.index("source=Path(")]+"source="+repr(src('op4_coldfire'))+"\n"+s[s.index('from inspect71 import'):]
m=install('routes72',s)
from routes72 import *
if sys.argv[1]=='init':
 test=(root.parent/'hw95a-recheck/init_anlg.py').read_text()
 exec(test[test.index('types=['):])
else:
 test=(root.parent/'hw95a/ui95.py').read_text()
 exec(test[test.index('sp0='):])
