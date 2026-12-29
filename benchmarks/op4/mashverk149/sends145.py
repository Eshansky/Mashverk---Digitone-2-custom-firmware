import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'wt144'))
from bench144 import *
import itertools
for slot in [0,86,87,88]:
 x=runner(local127)
 rows=[]
 def tap(s,op):
  rows.append(np.array([x.r(i) for i in range(0x250000,0x270000,4)],np.uint32))
 for j in range(15):
  if j==14:x.s.on_insn=tap;x.s.on_insn_pcs={0x1c1fef}
  a=bytearray(packet144(1,j,1))
  for k in (86,87,88):struct.pack_into('<H',a,168+2*k,(100 if k==slot else 0)<<8)
  x.go(bytes(a))
 if not slot:ref=rows[0];continue
 print('slot',slot)
 for _,group in itertools.groupby(enumerate(np.flatnonzero(rows[0]!=ref)),lambda x:x[0]-x[1]):
  g=[j for i,j in group]
  if len(g)<3:continue
  print(hex(0x250000+g[0]*4),len(g),rows[0][g[:3]].view('f4'))
