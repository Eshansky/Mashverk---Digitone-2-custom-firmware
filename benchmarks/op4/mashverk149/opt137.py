"""Safeguard the approved HW143 DSP changes before packaging."""
from pathlib import Path
from hashlib import sha256
base=Path(__file__).resolve().parent
old=base.parent/'wt136'
assert (base/'dsp136.py').read_bytes()==(old/'dsp136.py').read_bytes()
meter=(base/'meter136.py').read_text()
assert 'LCNTR = 21, DO peakend UNTIL LCE;' in meter
assert 'R0 = MAX(R0, R1), R1 = DM(I1, M6);' in meter
assert sha256((base/'final7.bin').read_bytes()).hexdigest()=='6486fc2aec2ea3d57ac405222e3af53d0d518dfdba31752088769a3f0569a0e8'
print('PASS original BUS processing, pipelined detector and approved SHARC image')
