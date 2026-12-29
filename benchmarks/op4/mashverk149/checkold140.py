from kernel import *
from dnfw.image import bootstream as bs
import sys;sys.path.append(str(p.parent/"opt124d"))
import filter131 as fi,inspect,loc115
loc115.p=p
fw=(p.parent/'wt139r/final7.bin').read_bytes()
bank,=[a+b.index(fi.l.bank) for a,b in bs.load_regions(fw) if fi.l.bank in b]
for a,b in [(CODE,voice()),(fi.FILTER,fi.code(bank))]:
 print(hex(a),len(b),bs.read_span(fw,a,len(b))==b)
for h in bs.walk(fw).blocks:
 if any(abs(h.target-i)<0x2000 for i in (CODE,fi.FILTER,0x200e9800)) :print(hex(h.target),h.count)
