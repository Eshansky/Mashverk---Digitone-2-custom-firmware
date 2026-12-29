import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'wt144'))
from bench144 import *
import time
x=runner(local127)
print('dsp',local127.p,dir(x.mem),dir(x.s)[:35])
print('peq',peq70.slots,peq70.defaults)
for j in range(128):
 if j%16==0:print(j,(0x401d88d8+4*j),int.from_bytes((here/'cf.bin').read_bytes()[0x1d84d8+4*j:0x1d84dc+4*j],'big'))
