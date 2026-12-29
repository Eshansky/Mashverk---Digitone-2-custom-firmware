from kernel import *
import peq70
d=(p.parent/'wt144/final7.bin').read_bytes()
for h in bs.walk(d).blocks:
 if h.target<0x20000000 or h.flags or not h.count:continue
 raw=bs.read_span(d,h.target,h.count)
 if peq70.bank[:64] in raw:print('peq',hex(h.target+raw.index(peq70.bank[:64])))
for a in [0x200e7400,0x200ea000]:
 for k in [0,8,40,64,90,114,127]:
  print(k,struct.unpack('<4f',bs.read_span(d,a+16*k,16)))
