import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'wt144'))
from bench144 import *
x=runner(local127)
def w(pc,addr,val,*a):
 if addr in (0x25af68,0x25b268,0x25b568,0x258f68,0x268438): print('wr',hex(pc),hex(addr),hex(val))
w.writes_only=True
def v(s,op):print('pc',hex(s.pc),[x.mem.rf(a) for a in (0x25af68,0x25b268,0x25b568,0x258f68)])
for j in range(13):
 a=bytearray(packet144(1,j,1))
 for k in (86,87,88):struct.pack_into('<H',a,168+2*k,100<<8)
 if j==12:x.mem.watch=w;x.s.on_insn=v;x.s.on_insn_pcs={0x1c1fef,0x1c3044,0x1c3082}
 x.go(bytes(a))
