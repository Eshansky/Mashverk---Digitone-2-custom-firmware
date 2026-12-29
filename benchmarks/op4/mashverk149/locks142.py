from lab97 import *
from types import SimpleNamespace
exec((y/'locks135.py').read_text().split('from types import SimpleNamespace')[1].split('for t in range(16):u.mem_write')[0])
for t in range(16):u.mem_write(snd(t)+222,bytes([20+t%2]))
dr=SimpleNamespace(slots=[32,35,36,38,40,41,42,43],ids=[])
exec('for group in '+(y/'locks135.py').read_text().split('for group in ')[1].replace('BUS native','STRING/LOGIC native').replace('2 controls','8 controls'))
