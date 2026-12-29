"""Verify the exact test image, guard and voice data against the previous build."""
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.firmware.verify import verify
import json,hashlib
out=Path('../benchmarks/op4')
builds=Path('../builds')
old=load((builds/'OP4-startup-emulator-only.syx').read_bytes())
data=(builds/'OP4-HW5-candidate.syx').read_bytes()
fw=load(data)
assert verify(fw).ok
assert hashlib.sha256(old.container.find(3).unpack()).digest()==hashlib.sha256(load((Path("../builds")/"OP4-fast-emulator-only.syx").read_bytes()).container.find(3).unpack()).digest()
assert hashlib.sha256(fw.container.find(3).unpack()).hexdigest()=="52a7434fa8414cd71d998d609b5aed5aac9c46382eb4fa889036128aadb9be6f"
assert fw.container.find(7).unpack()==(out/'op4.bin').read_bytes()
assert (out/'before-startup/guard.py').read_bytes()==Path('src/dnfw/perc/guard.py').read_bytes()
defaults=bytearray((out/'pre-hw5/mac.bin').read_bytes())
defaults[44:48]=bytes([64]*4)
assert (out/'mac.bin').read_bytes()==defaults
print(hashlib.sha256(data).hexdigest(),'verified, HW5 ColdFire verified, guard source and converted defaults verified',flush=True)
def read(folder,key):
 return json.loads((folder/('startup-'+key+'.json')).read_text())
if __name__=='__main__':
 import sys
 for key in sys.argv[1:]:
  rows=read(out,key)
  assert len(rows)==8 and rows[-1]['trigger']
  assert all(r['load']<100 and not r['skips'] for r in rows),key
  assert all(all(v and v>0 for v in r['raw'][:8]) for r in rows[1:])
  if key=='eight':
   assert [r['pcm'] for r in rows]==[r['pcm'] for r in read(out/'pre-hw5',key)]
   print('eight: all 8 x 256 samples bit-exact')
  print(key,'pass')
