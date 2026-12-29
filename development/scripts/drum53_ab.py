from ana_test import *
import drum_layout as dr,ana_test
old=sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw53/op4.bin').read_bytes())
new=mem
orig=h.set_mnm
w.slots=dr.slots
for k,t in [(4,14),(0,5),(1,11),(2,12)]:
 def controls(_,p):
  orig(6,p);h.mem.put(M.FRAME+148,t)
 h.set_mnm=controls
 w.raw=dr.kickraw if t==14 else dr.raw
 for j in range(4):
  v=dr.defaults[k].copy();v[8 if t==14 else 1]=j
  def bits(stream):
   ana_test.mem=stream
   x,_=play(stream,v,16,trigs=(0,10),off=8)
   assert max(map(abs,x))>0
   return struct.pack('<512f',*x)
  result=bits(new)
  if t==5:
   if not j:retired=result
   if j==1:assert retired==result
   if j:print('PERC',j,hashlib.sha256(result).hexdigest(),flush=True)
  else:
   assert result==bits(old)
   print(t,j,'512 samples identical',flush=True)
