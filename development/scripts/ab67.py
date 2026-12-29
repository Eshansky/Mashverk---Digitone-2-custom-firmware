import op4_test as op,wave_test as w, chip_test as ch,cz17_test as cz,ana_test as an
from pathlib import Path
import math,struct
from dnfw.firmware.load import load
def image(file):
 return op.sharcldr.LoadedMemory.from_stream(load(Path('../builds/'+file).read_bytes()).container.find(7).unpack())
a=image('HW66/DN2-HW66-OS1.11.syx')
b=image('OP4-HW67-candidate.syx')
for name,m,patch in [('OP-4',op,op.patch),('WAVE',w,w.w.defaults),('CHIP',ch,ch.w.defaults)]:
 def play(mem):
  m.mem=mem
  y,_=m.play(mem,patch,n=3)
  assert all(map(math.isfinite,y)) and max(map(abs,y))>0,name
  return struct.pack('<%df'%len(y),*y)
 assert play(a)==play(b),name
 print(name,'96 identical samples',flush=True)

import west_test as west
def osc(mem,t):
 west.mem=mem
 west.h.set_mnm=lambda a,k:west.orig(t,k)
 return west.audio(west.sc.defaults,3)
assert osc(a,10)==osc(b,10)
print('WEST 96 identical samples')
