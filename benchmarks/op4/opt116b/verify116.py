"""Independently re-read both transport files. Guard and setup tables must be identical."""
from candidate116 import *
import candidate115 as prev
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from dnfw.perc import costs as C
from dnfw import safety
from build94 import STOCK
import struct
assert __debug__
print(syx.name,hashlib.sha256(syx.read_bytes()).hexdigest())
orig=p.parents[2]/'builds/HW115/DN2-HW115-OS1.11.syx'
assert orig.read_bytes()==prev.syx.read_bytes()
fa,fb=[load(f.read_bytes()).container for f in (orig,syx)]
assert all(fa.find(k)==fb.find(k) for k in (2,3,4,5,8))
ok,_=safety.report(safety.preflight(load(STOCK.read_bytes()),syx.read_bytes()))
assert ok
print('Package preflight and byte identity of ColdFire and sections 2,4,5,8 PASS')
a,b=prev.dsp,dsp
wa,wb=map(bs.walk,(a,b))
assert wa.entry_point==wb.entry_point and len(wa.blocks)==len(wb.blocks)
diff={}
for i,j in zip(wa.blocks,wb.blocks):
 assert (i.target,i.flags,i.argument)==(j.target,j.flags,j.argument)
 if a[i.offset:i.end]==b[j.offset:j.end]:continue
 diff[i.target]=(i.count,j.count)
 assert i.target%32==j.count%32==0
 assert all(k.target==j.target or k.target+k.count<=j.target or k.target>=j.target+j.count for k in wb.blocks)
assert diff=={0x200e4000:(3392,4192),0x200e6000:(4320,4640),0x200a8000:(1984,1600)}
for adr,(before,after) in diff.items():print('Audio kernel',hex(adr),before,after)
for adr in (D.dm_to_load(D.GRAN_STATE_DM+0x700),D.WORST_DDR+C.MNM_BASE*4):
 pair=[bs.read_span(img,adr,72) for img in (a,b)]
 assert pair[0]==pair[1]
 print('Unchanged values',hex(adr),struct.unpack('<18I',pair[1]))
assert bytes.fromhex('0c8000055f006394') in fb.find(3).unpack()
assert len(b)==995650 and len(b)-len(a)==736
print('Guard and 352000 budget unchanged. Only three audio kernels changed, delta +736 bytes PASS')
