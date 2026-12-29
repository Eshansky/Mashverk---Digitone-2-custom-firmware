"""Forward load and rollback check with both complete binaries."""
from pathlib import Path
src=Path('scripts/op4_coldfire.py').read_text()
old={}
exec(src.replace('OP4-HW69a-candidate.syx','HW68/DN2-HW68-OS1.11.syx').replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw69/hw41/env.json'),old)
new={}
exec(src,new)
for p in (old,new):p['u'].reg_write(p['UC_M68K_REG_SR'],0x2700)
a=old['kit'];s=a+52;buf=0x80030000
def row(p,s=s):return [p['call'](p['env']['ext_get'],s,j)&65535 for j in range(8)]
def load(p,data,dest=a):
 p['u'].mem_write(buf,data)
 p['call'](0x400ddc52,dest,buf,0,0,0,0)
def save(p):
 p['call'](0x400dde44,buf,a,0)
 return bytes(p['u'].mem_read(buf,10752))
init=row(old)
for j,w in enumerate([256,48<<8,78<<8,71<<8,69<<8,256,0x2300,12817]):
 old['call'](old['env']['ext_set'],s,j,w)
old['u'].mem_write(s+223,b'\6')
before=row(old)
oldkit=save(old);load(new,oldkit)
assert row(new)==before and new['u'].mem_read(s+223,1)==b'\6'
print('Gate depth register',hex(new['call'](new['env']['ext_get'],s,15)))
assert new['call'](new['env']['ext_get'],s,15)&65535==0
dst=0x80050000
# The isolated CPU harness has no COW-string allocator for the trailing MIDI
# labels generated from an empty kit. Keep all 16 audio sounds intact.
newkit=save(new)
load(old,newkit[:6140]+oldkit[6140:],dst)
assert row(old,dst+52)==before and old['u'].mem_read(dst+52+223,1)==b'\6'
print('HW68 MOD + LPG to HW69 back to HW68 with gate unchanged PASS')
new['u'].mem_write(s+223,b'\7')
new['call'](new['env']['ext_set'],s,15,127<<8)
dst=0x80070000
# The isolated CPU harness has no COW-string allocator for the trailing MIDI
# labels generated from an empty kit. Keep all 16 audio sounds intact.
newkit=save(new)
load(old,newkit[:6140]+oldkit[6140:],dst)
print('HW68 reads HW69 gate+PULTEC as default MOD',row(old,dst+52)==init,'filter',old['u'].mem_read(dst+52+223,1)[0])
