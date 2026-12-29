from test144 import *
import checkcap144
from dnfw.firmware.load import load
assert load((y/'stage/DN2-HW144-OS1.11.syx').read_bytes()).container.find(7).unpack()==local127.dsp
for f in [5,8,6,2,3,4,7,1,0]:sample(fx=f,frames=42)
for n in (14,15):sample(n,fx=8,frames=48)
for f in [5,8,4,7]:sample(fx=f,frames=44,multi=4,fl=1 if f!=5 else 0)
for i in (8,9,10):sample(fx=8,frames=56,multi=4,fl=i)
sample(fx=8,frames=64,pressure=120000)
print('BUS suite PASS',flush=True)
