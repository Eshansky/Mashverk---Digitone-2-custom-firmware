"""Local HW114 build from verified HW113a and the stock OS 1.11 container."""
from dnfw.osport.port import assemble
from dnfw import safety
from pathlib import Path
STOCK=Path("../firmware/Digitone_II_OS1.11.syx")
from hw21_weights import weights
wc=[0]*5+list(weights.values())
from windows import img,fw,raw,load,outer
from layout114 import *
from shift114 import compact
from twin114 import result
from hashlib import sha256
import json
assert __debug__ and safety.VERSION=='1.11'
assert compact(img)==(p.parent/'resources113a/compact.bin').read_bytes()
intermediate=compact(result)
assert intermediate==(p.parent/'resources113a/combined.bin').read_bytes()
assert any(lo<=code and start+size<=hi for label,lo,hi in outer)
dsp=layout(intermediate)
cf=fw.find(3).unpack()
# No changes to the dispatch / guard or costs. Validate both sets of weights.
assert cf.count(struct.pack('>16I',*wc))==1 and bytes.fromhex('0c8000055f006394') in cf
assert bs.read_span(dsp,D.dm_to_load(D.GRAN_STATE_DM+0x700),64)==struct.pack('<16I',*wc)
assert bs.read_span(img,0x200c0000,0x11220)==bs.read_span(dsp,0x200c0000,0x11220)
print('Fixed guard table',wc,'352000 unchanged')
data=assemble(STOCK.read_bytes(),cf,dsp)
ok,msg=safety.report(safety.preflight(load(STOCK.read_bytes()),data));print(msg)
assert ok
out=load(data).container
for k in (2,3,4,5,8):assert out.find(k)==fw.find(k),k
assert out.find(3).unpack()==cf and out.find(7).unpack()==dsp
assert len(dsp)<1048576
f=p/'stage/DN2-HW114-OS1.11.syx'
f.parent.mkdir(exist_ok=True)
f.write_bytes(data)
(f.parent/'SHA256SUMS').write_text(sha256(data).hexdigest()+'  '+f.name+'\n')
sizes=dict(pkg=len(data),sha=sha256(data).hexdigest(),usb=safety.usb_upgrade_bytes(data),dsp=len(dsp),free=1048575-len(dsp),stored=len(out.find(7).stored),blocks=len(bs.walk(dsp).blocks),sha7=sha256(dsp).hexdigest(),sha3=sha256(cf).hexdigest())
(p/'sizes.json').write_text(json.dumps(sizes,indent=2))
print(sizes)
