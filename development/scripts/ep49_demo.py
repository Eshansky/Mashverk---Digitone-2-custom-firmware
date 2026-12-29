from pathlib import Path
import math,struct,wave
root=Path('../builds/HW49')
demo=[]
for mode in (0,1):
 for velocity in (38,116):
  v=struct.unpack('<23040f',(root/f'checks/ep{mode}-{velocity}.pcm').read_bytes())
  assert all(map(math.isfinite,v))
  print(mode,velocity,max(map(abs,v)),max(map(abs,v[-128:])))
  demo.extend(v)
  demo.extend([0.]*(14400 if velocity==116 else 7200))
gain=29000/max(map(abs,demo))
with wave.open(str(root/'EP73.wav'),'wb') as f:
 f.setparams((1,2,48000,0,'NONE','not compressed'))
 f.writeframes(struct.pack('<%dh'%len(demo),*(round(z*gain) for z in demo)))
