from layout114 import *
from dnfw.firmware.load import load
import json,hashlib
syx=p/'stage/DN2-HW114-OS1.11.syx'
raw=syx.read_bytes()
meta=json.loads((p/'sizes.json').read_text())
assert hashlib.sha256(raw).hexdigest()==meta['sha']
dsp=load(raw).container.find(7).unpack()
assert hashlib.sha256(dsp).hexdigest()==meta['sha7']
def words(m,a,n):return [m.r(a+4*k) for k in range(n)]
def check(m,post=False):
 expected=[0x2e3b00+t*128 if post and t<2 else old+t*128 if t<8 else pointer(t) for t in range(16)]
 for a in (primary,mirror):
  got=words(m,a,16)
  assert got==expected,(hex(a),list(map(hex,got)),list(map(hex,expected)))
 assert len(set(expected))==16
