from dsp135 import *
from kernel import p
import inspect
loc.p=p
fw=(p.parent/'wt139r/final7.bin').read_bytes()
a=z.control()
print(hex(z.BASE),len(a),bs.read_span(fw,z.BASE,len(a))==a)
print('before',bs.read_span(fw,z.BASE,24).hex(),a[:24].hex())
print('codes',[(hex(h.target),h.count)for h in bs.walk(fw).blocks if h.target>=0x200e9000 and h.target<0x20101000])
