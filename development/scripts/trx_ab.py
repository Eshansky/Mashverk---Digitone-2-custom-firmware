from wave_test import *
from dnfw.md import machines as mm
import sys
which=sys.argv[1]
cf=which=='HW14CF'
fn=out/'hw14cf/experiment.syx' if cf else Path('../builds/OP4-'+which+'-candidate.syx')
stream=load(fn.read_bytes()).container.find(7).unpack()
if cf:
 import wave_test
 wave_test.mem=mem=sharcldr.LoadedMemory.from_stream(stream)
 h.words[0x82037084]=0x4D4E5442
 h.words.update({0x82030000+j*4:x[0] for j,x in enumerate(struct.iter_unpack('<I',core.tables_bytes()))})
else:assert (out/'op4.bin').read_bytes()==stream
func=h.set_controls
for n,name in enumerate(mm.NAMES[:14]):
 if n%3!=int(sys.argv[2]):continue
 h.set_controls=lambda k,v:func(k,live.defaults(name))
 pcm,steps=play(mem,n=8,md=n,trigs=(0,5))
 assert any(pcm)
 blob=struct.pack('<256f',*pcm)
 path=out/'hw14'/(name+'.ref')
 if which=='HW13':path.write_bytes(blob)
 else:assert blob==path.read_bytes(),name
 print(which,name,hashlib.sha256(blob).hexdigest()[:12],sum(steps),flush=True)
