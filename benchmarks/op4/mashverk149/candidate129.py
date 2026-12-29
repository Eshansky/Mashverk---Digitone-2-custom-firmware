from pathlib import Path
from dnfw.firmware.load import load
from candidate114 import check
import hashlib
p=Path(__file__).parent
syx=p/'stage/DN2-HW149-OS1.11.syx'
assert hashlib.sha256(syx.read_bytes()).hexdigest()==(p/'stage/SHA256SUMS').read_text().split()[0]
dsp=load(syx.read_bytes()).container.find(7).unpack()
assert dsp==(p/'final7.bin').read_bytes()
