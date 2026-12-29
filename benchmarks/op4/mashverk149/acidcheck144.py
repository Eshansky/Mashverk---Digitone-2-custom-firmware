from bench144 import *
local127.dsp=(root144/'proto144.bin').read_bytes()
exec((root144/'checkfold144.py').read_text())
from motion144 import *
test('16 OP-4 and 4 ACID + COMP, active inserts',groups=4,kind=8,mode=10,fx=0x6000,fl=10)
