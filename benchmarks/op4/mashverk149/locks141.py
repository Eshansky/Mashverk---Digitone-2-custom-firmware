from lab97 import *
from types import SimpleNamespace
exec((y/'locks135.py').read_text().split('from types import SimpleNamespace')[1].split('for t in range(16):u.mem_write')[0])
for t in range(16):u.mem_write(snd(t)+222,bytes([17+t%2]))
dr=SimpleNamespace(slots=[25,64,63],ids=[])
exec('for group in '+(y/'locks135.py').read_text().split('for group in ')[1].replace('BUS native','SPECTRAL/CYCLE native').replace('2 controls','3 controls'))
