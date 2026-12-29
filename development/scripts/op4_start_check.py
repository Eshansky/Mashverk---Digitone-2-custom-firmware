"""Check the packed image and the six-block regression scenarios."""
from pathlib import Path
import json, hashlib, statistics
from dnfw.firmware.load import load
from dnfw.firmware.verify import verify
out=Path('../benchmarks/op4')
before=load(Path('../builds/OP4-startup-emulator-only.syx').read_bytes())
data=Path('../builds/OP4-HW5-candidate.syx').read_bytes()
after=load(data)
assert verify(after).ok
assert hashlib.sha256(before.container.find(3).unpack()).digest()==hashlib.sha256(load((Path("../builds")/"OP4-fast-emulator-only.syx").read_bytes()).container.find(3).unpack()).digest()
assert hashlib.sha256(after.container.find(3).unpack()).hexdigest()=="52a7434fa8414cd71d998d609b5aed5aac9c46382eb4fa889036128aadb9be6f"
assert after.container.find(7).unpack()==(out/'op4.bin').read_bytes()
assert (out/'before-startup/guard.py').read_bytes()==Path('src/dnfw/perc/guard.py').read_bytes()
print('Verified',hashlib.sha256(data).hexdigest(),'HW5 ColdFire verified, guard source unchanged')
def rows(name):
 return json.loads((out/('startup-'+name+'.json')).read_text())
for name in ['1','5','switch','fm4','pink','pink-switch']:
 r=rows(name)
 idx=2 if 'switch' in name else 1
 assert len(r)==6 and r[idx]['trigger']
 assert all(b['skips']==0 and b['load']<100 for b in r),name
 assert all(min(b['raw'])>0 and len(b['pcm'])==b['n'] for b in r[idx:]),name
 print(name,'cold',r[0]['load'],'attack',r[idx]['load'],'mean',round(statistics.mean(b['load'] for b in r[idx:]),3),'peak',max(b['load'] for b in r[idx:]))
a,b=rows('5'),rows('switch')
assert len(set(a[1]['pcm']))==5
for i in range(4):
 assert a[1+i]['pcm']==b[2+i]['pcm'],i
print('Switch vs preloaded: 5 voices x 128 samples bit-exact')
