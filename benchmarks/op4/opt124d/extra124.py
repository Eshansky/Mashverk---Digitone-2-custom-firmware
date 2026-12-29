from headroom import *
import candidate124 as checked
assert checked.dsp==mod.dsp
print(hashlib.sha256(checked.syx.read_bytes()).hexdigest())
for fxid in (6,7):
 for key in ('stock','serial','fm','wave','stress','all'):
  test(16,key,'time' if fxid==7 else 'fold',128,fxid,10)
for fxid in (6,7):
 for key in ('stress','all'):
  test(14,key,'time' if fxid==7 else 'fold',128,fxid,10)
