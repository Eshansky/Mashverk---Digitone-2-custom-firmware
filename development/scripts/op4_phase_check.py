"""PH B cancellation through the two emulator stages. Sound->mirror copy is synthetic."""
from op4_route_frame import *
import sys
v=bytearray(patch)
v[:8]=bytes([7,0,1,0,64,100,64,0])
for i in range(4):v[8+8*i:16+8*i]=bytes([0,3,64,100 if i<2 else 0,0,85,127,64])
v[40:48]=bytes(8)
for mode in map(int,sys.argv[1:]):
 v[3]=mode
 for ph in ([0,32,64,96] if mode==0 else [0,64]):
  v[45]=ph
  x=run(v)
  print('mode',mode,'PH B',ph,'getter',call(0x4003713c,ps,extra_ids[5])>>8,'sound',u.mem_read(snd+20+82,2).hex(),'mirror',u.mem_read(mirror+34+82,2).hex(),'first',x[0],'peak',max(map(abs,x)),flush=True)
  if ph==0:ref=x
  elif ph==64:
   if mode!=4:assert max(map(abs,x))<.00001
   else:assert x!=ref
