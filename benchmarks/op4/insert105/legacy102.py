"""Read real HW102 kit fixtures and check migration, including MOD and Reverse."""
from lab97 import *
exec((y/'kits97.py').read_text().split('for n in range(10):')[0])
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob)
 base=state()
 data=(y.parent/'insert102'/f'kit100-{n}.bin').read_bytes()
 loadkit(data)
 old=state()
 new=savekit()
 for t,r in enumerate(old):
  m=(t+n)%4
  assert r[:8]==base[t][:8],(n,t,r,base[t])
  at=60+t*359
  if m in (0,3):
   assert r[13]>>12==(4+m)
   if m==3:assert data[at:at+359]==new[at:at+359],(n,t)
   else:
    assert r[15]&127==64
    def controls(raw):
     pack=raw[at+28]+(raw[at+29]<<8)+(raw[at+354]<<16)
     words=[raw[at+37+8*k] for k in range(4)]
     return [v for i,x in enumerate(words) for v in (x&127,(x>>7)|(((pack>>(6*i))&63)<<1))]
    before,after=controls(data),controls(new)
    assert after==before[:6]+[64,before[7]],(before,after)
  else:
   assert r[13]==r[15]==0,(n,t,r)
 loadkit(new)
 assert state()==old and savekit()==new
print('10 HW102 kits, 40 Tape migrated at neutral bias, 40 unchanged Reverse sounds, 80 retired with gate depth 0, 160 preserved MOD rows and stable resave PASS')
