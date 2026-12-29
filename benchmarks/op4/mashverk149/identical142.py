from pathlib import Path
from dnfw.firmware.load import load
exec(Path(__file__).with_name('sweep140.py').read_text().split('for t in [0,')[0])
class Old:
 p=Path(__file__).resolve().parent.parent/'wt141s'
 dsp=(p/'final7.bin').read_bytes()
for version,img in [(141,Old),(143,local127)]:
 assert load((img.p/f'stage/DN2-HW{version}-OS1.11.syx').read_bytes()).container.find(7).unpack()==img.dsp
 print(version,hashlib.sha256(img.dsp).hexdigest())
for t in range(19):
 if t==4:continue
 xs=[Run(Old),setup135()]
 put(xs[0].x,0,np.concatenate([tone(),-tone()]));put(xs[0].x,127,tone())
 for j in range(32):
  f=packet(t,j,2,1)
  for x in xs:x.go(f)
  a,b=[floats(x,0x257ee8,128) for x in xs]
  assert a.tobytes()==b.tobytes(),(t,j,np.max(abs(a-b)))
 print('bit exact dry lanes',t)
print('PASS HW141 comparison 18 IDs x 32 blocks')
