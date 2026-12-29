"""HW136 stereo BUS and return audio telemetry."""
from pathlib import Path
from dsp135 import *
import hashlib
lab=Path(__file__).resolve().parent
orig=lab.parent/'wt135'
loc.p=lab
fw=(orig/'final7.bin').read_bytes()
assert hashlib.sha256(fw).hexdigest()=='efd47538e3497dc38bd24dd864acb152107ea9097cf2d35283853d66a3bc2153'
# Reuse the verified HW135 idle guard and source/feedback checks unchanged.
src=(orig/'dsp135.py').read_text()
start=src[src.index('def bus():'):src.index(' g.lsh(6,6,8);c(12,0x259f68)')]
start=start.replace(' frame48.fetch(g,43);', ''' frame48.fetch(g,40);g.lsh(10,4,-14);c(12,1);i(10,10,'AND',12)
 frame48.fetch(g,43);''')
end=src[src.index(" g.jump_abs('',0xbe12bf,'normal output')"):src.index('def side():')]
stereo="""
 # Read the previous complete stereo track. Left and right lanes swap
 # primary and secondary samples. 0 = mid only, 64 = unchanged, 127 ~ 2x side.
 g.lsh(6,6,8);c(12,0x258f68);i(6,12,'+',6);g.seti(1,6)
 g.lsh(8,9,2);c(12,MAP+16);i(8,8,'+',12);g.seti(4,8)
 g.ldi(4,0,4);g.ldi(5,16,4);g.sti(16,4,4)
 g.ld(2,MAP+12);i(2,2,'AND',3);g.jump('NE','ramp')
 g.e('R5 = PASS R4;')
 g.place('ramp');f(4,4,'-',5);fc(12,1/32);f(4,4,'*',12)
 fc(6,1);c(12,0);g.e('COMP(R10,R12);');g.jump('EQ','left')
 fc(6,-1)
 g.place('left');f(4,4,'*',6);f(5,5,'*',6)
 fc(6,0.5);fc(7,5.345)
 g.e('LCNTR = 32, DO copyend UNTIL LCE;')
 g.ldi(1,32,1);g.ldpost(0,1);f(2,0,'-',1);f(0,0,'+',1)
 f(5,5,'+',4);f(0,0,'*',6);f(2,2,'*',5);f(0,0,'+',2);f(0,0,'*',7)
 g.raw('copyend:');g.stpost(3,0)
"""
exec(start+stereo+end)
def stereo_end():
 g=z.start('side')
 for offset in (0,8):
  g.ld(0,MAP+offset);g.st(MAP+offset+4,0);g.iconst(0,0);g.st(MAP+offset,0)
 g.e('I5 = 0x002578b8;');g.jump_abs('',0x1c1f9f,'resume')
 return loc.asm(g,'side',SIDE)
dst=bytearray()
from meter136 import meter136,replace136
m=stereo_end()
assert len(m)<=256
items={BUS:pad(bus()),SIDE:pad(m.ljust(256,b'\0')+meter136())}
for h in bs.walk(fw).blocks:
 if h.target in items:
  data=items.pop(h.target)
  print(hex(h.target),h.count,'to',len(data));assert len(data)<=1792
  dst+=bs.block(h.target,data)
 else:dst+=fw[h.offset:h.end]
assert not items
replace136(dst,lab)
out=D._finish(dst)
print('DSP lab',len(out),hashlib.sha256(out).hexdigest())
(lab/'final7.bin').write_bytes(out)
