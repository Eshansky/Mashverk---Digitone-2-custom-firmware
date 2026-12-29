"""Replay unedited initial ColdFire control frames on the fresh SHARC simulation."""
from pathlib import Path
import sys,struct,hashlib
from release107 import CANDIDATE,load
from emu import snapshot
tools=Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()
sys.path.insert(0,str(tools))
sys.path.append(str(Path('../music/Snowglass/.audiolibs').resolve()))
import dn2frame as sf,simc
import anlg96
root=Path(__file__).resolve().parent
d=CANDIDATE.read_bytes()
print('HW113a',hashlib.sha256(d).hexdigest())
dsp_image=sf.image_from_sec7(load(d).container.find(7).unpack())
def new():
 sh=sf.Frame(dsp_image,root/'c-113a-main.snap.gz',cls=simc.CSim)
 assert sh.s.pc==0x1ca83e and sh.s.icount==561840248
 assert all(sh.s.mem.r(anlg96.STATE+i*4)==0 for i in range(256))
 return sh
if sys.argv[1]=='automatic':
 data=(root/'app-frames.bin').read_bytes()
 digest=hashlib.sha256(data).hexdigest()
 assert digest in (root/'automatic.log').read_text()
 assert len(data)==128*2688
 sh=new()
 counts=[]
 for i in range(128):
  raw=sf.swap16(data[2688*i:2688*(i+1)])
  assert raw[:2]==b'\x03\x00',raw[:12]
  counts.append(sh.block(raw))
  assert not sh.s.pcstk and not sh.s.loopstk
 print('Task 6 startup to SHARC, 128 frames PASS',min(counts),max(counts),digest)
elif sys.argv[1]=='route':
 sh=new()
 for i,v in enumerate([0,127,64,0]):
  data=sf.swap16((root/('tx%d.bin'%i)).read_bytes())
  assert len(data)==2688 and data[:2]==b'\x03\x00'
  assert struct.unpack_from('<H',data,296)[0]==v<<8
  for j in range(8):
   cycles=sh.block(data)
   mean=struct.unpack('<f',struct.pack('<I',sh.s.mem.r(anlg96.STATE)))[0]
   assert abs(mean-v/127)<2e-6,(v,mean,j)
   assert not sh.s.pcstk and not sh.s.loopstk
  print('ANLG',v,'SHARC normalized',mean,'last block insns',cycles)
 assert all(sh.s.mem.r(anlg96.STATE+i*4)==0 for i in range(5))
 print('WAVETONE G to frame to DSP, reset to zero PASS')
else:
 snapshotname=sys.argv[1]
 src=(root/'audio_irq.py').read_text().split('valid=0')[0]
 sys.argv=['irq','113a','113a',snapshotname]
 exec(compile(src,'audio_irq.py','exec'))
 assert irq(0)=='idle'
 resume()
 sh=new()
 digest=hashlib.sha256()
 counts=[]
 for i in range(128):
  assert irq(i+3)=='ok'
  data=bytes(u.mem_read(0x80005e60,2688))
  digest.update(data)
  raw=sf.swap16(data)
  assert raw[:2]==b'\x03\x00',raw[:12]
  counts.append(sh.block(raw))
  assert not sh.s.pcstk and not sh.s.loopstk
 print('Unmodified packets from CF to DSP',len(counts),'range',min(counts),max(counts),'hash',digest.hexdigest())
 assert digest.hexdigest()=='4620563232d6d74e0d53079093716d9a7f71ba0447942d60eb9fe095c08de5dd'
 print('Startup frame replay on the booted DSP PASS')
