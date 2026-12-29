from kernel import *
import engine as e
print(e.__file__,hex(e.PG),hex(e.RX),hex(e.SM.TDM_RX),hex(e.SM.TDM_PAGE),hex(e.BASE))
d=(p.parent/'wt143f/final7.bin').read_bytes()
m=0x20080000
for b in sorted(bs.walk(d).blocks,key=lambda b:b.target):
 a=b.target
 if not 0x20080000<=a<0x20100000:continue
 if a-m>=64:print('gap',hex(m),a-m)
 if b.count>0:print(hex(a),b.count,'z' if b.flags else '-')
 m=a+b.count
