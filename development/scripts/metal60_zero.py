from ana_test import *
import drum_layout as dr,ana_test,sys
old=sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw60/op4.bin').read_bytes())
new=mem
orig=h.set_mnm
def controls(_,p):
 orig(6,p);h.mem.put(M.FRAME+148,12)
h.set_mnm=controls
w.slots=dr.slots;w.raw=dr.raw
for j in range(4):
 v=dr.defaults[2].copy();v[1]=j;v[12:15]=[0]*3
 def bits(stream):
  ana_test.mem=stream
  x,_=play(stream,v,8,trigs=(0,5))
  assert max(map(abs,x))>0
  return struct.pack('<256f',*x)
 assert bits(old)==bits(new),j
 print(j,'neutral identical',flush=True)
