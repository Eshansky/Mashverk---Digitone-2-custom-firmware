from pathlib import Path
import math,wave,struct
root=Path('../builds/HW52')
with wave.open(str(root/'KICK-HW52.wav'),'wb') as out:
 out.setparams((1,2,48000,0,'NONE','NONE'))
 for k in (0,1,2,3):
  pcm=struct.unpack('<11520f',(root/f'checks/k{k}.pcm').read_bytes())
  assert abs(pcm[0]-float((root/f'checks/demo{k}.log').read_text().split('[')[1].split(',')[0]))<1e-8
  hit=[round(32767*s*math.exp(-i/4600)*min(1,(11519-i)/1000)) for i,s in enumerate(pcm)]
  out.writeframes((struct.pack('<11520h',*hit)+bytes(24960))*2)
