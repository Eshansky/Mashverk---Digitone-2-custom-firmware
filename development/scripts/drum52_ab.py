from ana_test import *
import drum_layout as dr
old=sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw52/op4.bin').read_bytes())
new=mem
import ana_test
orig=h.set_mnm
w.slots=dr.slots;w.raw=dr.raw
for k,t in enumerate(dr.types[:3]):
 def controls(_,p):
  orig(6,p);h.mem.put(M.FRAME+148,t)
 h.set_mnm=controls
 w.slots=dr.slots[:dr.count(t)]
 for j in range(4):
  v=dr.defaults[k].copy();v[1]=j

  def playbits(stream):
   ana_test.mem=stream
   x,_=play(stream,v,8,trigs=(0,5),off=4)
   assert max(map(abs,x))>0
   return struct.pack('<256f',*x)
  assert playbits(old)==playbits(new)
  print(dr.models[k][j],'256 identical samples',flush=True)
