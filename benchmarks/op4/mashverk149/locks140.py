from lab97 import *
from types import SimpleNamespace
exec((y/'locks135.py').read_text().split('from types import SimpleNamespace')[1].split('for t in range(16):u.mem_write')[0])
dr=SimpleNamespace(slots=[65,76,77],ids=[])
exec('for group in '+(y/'locks135.py').read_text().split('for group in ')[1])
