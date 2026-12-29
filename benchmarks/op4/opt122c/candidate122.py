from cand import *
from dnfw.firmware.load import load
import hashlib
syx=p/'stage/DN2-HW122-OS1.11.syx'
assert hashlib.sha256(syx.read_bytes()).hexdigest()==(p/'stage/SHA256SUMS').read_text().split()[0]
assert load(syx.read_bytes()).container.find(7).unpack()==dsp
