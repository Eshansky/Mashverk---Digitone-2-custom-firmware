import op4_test as op,wave_test as w, chip_test as ch,cz17_test as cz,ana_test as an
from pathlib import Path
import math,struct
from dnfw.firmware.load import load
def image(file):
 return op.sharcldr.LoadedMemory.from_stream(load(Path('../builds/'+file).read_bytes()).container.find(7).unpack())
a=image('HW30/DN2-PULSAR-HW30-OS1.11.syx')
b=image('OP4-HW31-candidate.syx')
for name,m,patch in [('TRX-BD',op,None),('OP-4',op,op.patch),('WAVE',w,w.w.defaults),('CHIP',ch,ch.w.defaults),('CZ',cz,cz.w.defaults),('ANA',an,an.w.defaults)]:
 def play(mem):
  m.mem=mem
  y,_=m.play(mem,patch,n=12)
  assert all(map(math.isfinite,y)) and max(map(abs,y))>0,name
  return struct.pack('<%df'%len(y),*y)
 assert play(a)==play(b),name
 print(name,'384 identical samples',flush=True)
