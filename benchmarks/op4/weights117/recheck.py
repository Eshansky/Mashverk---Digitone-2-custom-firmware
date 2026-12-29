from timed117 import *
import contextlib
print('HW116',hashlib.sha256(hw116.syx.read_bytes()).hexdigest())
for k in ('cal','edge'):
 out='calibration' if k=='cal' else k
 with (p/'recheck'/(out+'.log')).open('w') as h,contextlib.redirect_stdout(h):
  exec((p/(k+'117.py')).read_text().replace("from timed117 import *","from timed117 import *\np=p/'recheck'"),{})
 for ext in ['.csv','.log']:
  fn=out+ext
  assert (p/'recheck'/fn).read_bytes()==(p/fn).read_bytes(),fn
 print(out,'repeat identical',hashlib.sha256((p/(out+'.csv')).read_bytes()).hexdigest(),flush=True)
print('Rechecked both peaks and all slots PASS')
