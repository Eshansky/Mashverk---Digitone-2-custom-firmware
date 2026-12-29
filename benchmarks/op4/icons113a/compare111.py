"""Compare only the SYN drawing region, using the same UI assets and control values."""
import os,sys,subprocess,json
from pathlib import Path
root=Path(__file__).resolve().parent
code=(root/'names.py').read_text().split("ss=json.loads")[0]
code=code.replace('twin112-final/fresh','twin112-final/fresh')
code+="""
import hashlib
assert file.exists()
print(hashlib.sha256(file.read_bytes()).hexdigest())
def dump():
 pixels0=render()
 print(t,page,hashlib.sha256(str(sorted(pixels0)).encode()).hexdigest())
pages={5:2,6:6,7:3,8:4,9:5,10:4,11:2,12:2,13:2,14:2}
for t,count in pages.items():
 u.mem_write(kit+52+222,bytes([t]));call(sy['wr_names'])
 for page in range(count):
  event(2,16);event(4,1);event(4,16)
  put(sy['smp_knob_code'],0)
  dump()
  if t!=15:
   for k in (2,6):
    event(k,1,True);dump()
   event(2,1);event(2,9);dump();event(2,16)
  else:
   for k in (1,3,4,5,7,8):
    event(k,1,True);dump()
"""
def get(folder):
 env=dict(os.environ)
 env['PYTHONPATH']=str(folder)+':'+env['PYTHONPATH']
 return subprocess.check_output([sys.executable,'-c',code],env=env,text=True).splitlines()
before=get(root.parent/'twin112-final');after=get(root)
print('HW112',before[0],'HW113a',after[0])
assert before[0]!=after[0]
assert len(before)==len(after)
for a,b in zip(before[1:],after[1:]):assert a==b,(a,b)
print(len(after)-1,'rendering comparisons, all other custom SYN pages unchanged PASS')
