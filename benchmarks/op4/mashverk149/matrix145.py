from groups145 import *
from timed117 import trace
import inspect
body=inspect.getsource(run).replace(" x=runner(local127);", """ for t in range(12):
  call(env['select97'],snd(t),0,6)
  for k,v in enumerate((66,79,99,90,0,0,91,115)):val(t,120+k,v)
 x=runner(local127);""")
body=body.replace("  transmit(x,j)", """  if j==44:
   print('sources',list(map(hex,o[149:149+16*73:73])),flush=True)
   assert all((int(f)&0xf080)==0x6000 for f in o[149:149+16*73:73])
  transmit(x,j)""")
body=body.replace('  skips.append(', """  if j>=8:
   cnt=sum(pc==0xbe8554 for pc,stamp in trace())
   assert cnt==16, (j,cnt)
  skips.append(""")
exec(body)
for note in [False,True]:
 for gr in [[7,56,448,3584],[4095]*4,[4094,4093,4091,4087]]:
  run(('GATED ' if note else 'THRU ')+str(gr),10,8,note,True,gr,mods=True,allow=True)
print('PASS 4 BUS + 12 sources all active inserts')
