from dnfw.perc import dsl,program as P,machines as M
import frame48, random
r=random.Random(48)
for run in range(32):
 mem=dsl.Mem()
 for offset in range(0,16*146+300,4):
  mem.put(M.FRAME+offset,r.getrandbits(32))
 for track in range(16):
  a,b=dsl.Prog('run',mem),dsl.Prog('run',mem)
  for p in (a,b):
   p.iconst(9,track);P.t146(p,10,9)
  frame48.prepare(b)
  for slot in range(25,65):
   P.half(a,4,M.frame_offset(slot),10)
   frame48.fetch(b,slot)
   assert a.r[4]==b.r[4],(run,track,slot,a.r[4],b.r[4])
print('All 20480 frame reads match')
