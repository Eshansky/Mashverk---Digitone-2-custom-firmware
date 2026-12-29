from kernel import *
import layout131,drum_layout as dr,west_layout as w
print('dr',dr.ids,dr.slots,'cy',cy.ids,cy.slots)
fw=(p.parent/'wt140r/final7.bin').read_bytes()
for h in bs.walk(fw).blocks:
 a=h.target
 if 0x200e3ffe<=a<0x200e9000 or 0x2e0000<=a<0x2e6000 or 0x200b0000<=a<=0x200b5000:print(hex(a),h.count,h.flags)
