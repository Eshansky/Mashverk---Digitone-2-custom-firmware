from op4_coldfire import *
import ana_layout as an
old={}
exec(Path('scripts/op4_coldfire.py').read_text().replace('OP4-HW34-candidate.syx','HW33/DN2-HW33-OS1.11.syx').replace('hw34/','hw33/'),old)
blob,dest=0x80030000,0x80050000
for t in range(16):
 a=kit+52+1163*t
 old['u'].mem_write(a+222,bytes([10]))
 for i,slot in enumerate(an.slots):
  value=an.defaults[i] if i<15 else (0 if t==0 else (7*t+3*i)%128)
  old['u'].mem_write(a+20+2*slot,struct.pack('>H',an.raw(i,value)))
assert old['call'](0x400dde44,blob,kit,0)&255
u.mem_write(blob,bytes(old['u'].mem_read(blob,10415)))
assert call(0x400ddc52,dest,blob)&255
for t in range(16):
 a=dest+52+1163*t
 assert u.mem_read(a+222,1)[0]==10
 assert u.mem_read(a+70,80)==old['u'].mem_read(kit+52+1163*t+70,80)
 if t<2:print('stored HW33 spare slots on HW34',list(u.mem_read(a+20+2*slot,1)[0] for slot in an.slots[15:]))
print('16 ANA sounds migrated, no rewriting of unused SYN data')
