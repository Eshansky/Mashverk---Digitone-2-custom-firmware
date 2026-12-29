"""Read local HW122 only. Candidate machine IDs remain in emulator RAM."""
from pathlib import Path
import hashlib
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw.mods import platform
from dnfw import safety
work=Path(__file__).parent.resolve()
base=work.parents[2]/'builds/HW122/DN2-HW122-OS1.11.syx'
raw=base.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='7183143eeec7b385d089cf55958da09d8e0b9f6bcbfb5af7c065029e03d262d6'
fw=load(raw).container
app=fw.find(3).unpack()
assert app==(work.parent/'ui121/cf/cf.bin').read_bytes()
img=fw.find(7).unpack()
assert img==(work.parent/'opt122c/final7.bin').read_bytes()
if __name__=='__main__':
 print('Available SHARC bytes',1048575-len(img),'USB',2097152-safety.usb_upgrade_bytes(raw))
 for t,payload in platform.split(app)[1]:
  part=platform.area.CodeChunk.unpack(payload)
  print('CF',hex(part.load),len(part.image),part.bss,hex(part.load+len(part.image)+part.bss))
 src=(work.parent/'resources113a/windows.py').read_text()
 exec(src[src.index('outer=['):src.index('hi=0')])
 for tag,lo,hi in windows:
  allowed=[]
  for a in range(lo,hi,32):
   if any(s<a+32 and s+len(buf)>a for s,buf in regions):continue
   if allowed and allowed[-1][1]==a:allowed[-1][1]=a+32
   else:allowed.append([a,a+32])
  for a,b in allowed:
   if b-a>=1024:print(tag,hex(a),hex(b),b-a)
