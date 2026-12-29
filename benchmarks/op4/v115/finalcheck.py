from candidate115 import *
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw.perc import costs as C
from dnfw.mods import platform
import candidate114 as old
from hw21_weights import weights
import struct,sys,os
from dnfw import safety
raw=syx.read_bytes()
base=load(Path('../firmware/Digitone_II_OS1.11.syx').read_bytes())
ok,msg=safety.report(safety.preflight(base,raw));assert ok
fw=load(raw).container
cf=fw.find(3).unpack()
assert cf==(p/'cf/cf.bin').read_bytes()
assert bs.walk(dsp).entry_point==bs.walk(old.dsp).entry_point
for k in (2,4,5,8):assert fw.find(k)==load(old.raw).container.find(k)
assert all(0x200ac800>h.target or h.target>=0x200adc60 or not((h.target|h.count)&31)for h in bs.walk(dsp).blocks)
wc=[0]*5+[weights[k] for k in range(5,16)]
assert cf.count(struct.pack('>18I',*wc,15000,17500))==1 and bytes.fromhex('0c8000055f006394') in cf
assert bs.read_span(dsp,D.dm_to_load(D.GRAN_STATE_DM+0x700),72)==struct.pack('<18I',*wc,15000,17500)
a=D.WORST_DDR+C.MNM_BASE*4
assert bs.read_span(dsp,a,64)==bs.read_span(old.dsp,a,64)
assert bs.read_span(dsp,a+64,8)==struct.pack('<II',12000,14000)
print('Budget 352000. Fixed and guard tables, IDs 0..15 unchanged. New fixed weights 15000 and 17500, raw 12000 and 14000.')
print('Container, section bounds, preflight, boot entry, unchanged sections 2/4/5/8 PASS')
from ab115 import new115,new114
x=new115()
from dnfw.perc import guard as G
assert not x.s.pcstk and not x.s.loopstk
for a in [0x2e5260,0x2e5300,0x200e9000]:
 assert all(x.s.mem.r(a+4*k)==0 for k in range(32))
print('Post-boot scratch inspection PASS')
# The shared FX workspace is filled with coefficients by the boot routine.
y=new114()
assert bs.read_span(dsp,0x200ac908,4928)==bytes(4928)
for k in range(1232):assert x.s.mem.r(0x200ac908+k*4)==y.s.mem.r(0x80459388+k*4)
print('Shared FX initialized identically to HW114 across all 1232 words PASS')
