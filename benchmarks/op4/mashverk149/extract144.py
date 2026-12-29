from bus144 import *
sys.path.insert(1,str(p.parent/'opt124d'))
import inserts124 as ins
raw=ins.effect(False,FEND)
assert bs.read_span(base,ins.FOLD,len(raw))==raw
print(ins.__file__,len(raw),inspect.getsource(loc.asm))
