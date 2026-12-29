"""Verify the display-only HW88 delta against the released HW87 image."""
from pathlib import Path
from hashlib import sha256
from dnfw.firmware.load import load
from dnfw.mods import platform
from verify87 import SHA as previous_sha
import json
assert __debug__
BASE=Path('../builds/HW87/DN2-HW87-OS1.11.syx')
BUILD=Path('../builds/OP4-HW88-candidate.syx')
SHA='10662981507ae1ce1c9d3a0aa9283c48129c8151b8fb1ad9f9b661584a98c937'
OUT=Path('../builds/HW88')
PRE=Path('../backups/pre-hw88')
def verify_delta(build):
 assert sha256(BASE.read_bytes()).hexdigest()==previous_sha
 assert sha256(build.read_bytes()).hexdigest()==SHA
 old,new=[load(x.read_bytes()).container for x in (BASE,build)]
 for n in (2,4,5,7,8):assert old.find(n)==new.find(n),n
 a,b=[img.find(3).unpack() for img in (old,new)]
 assert len(a)==len(b) and sum(x!=y for x,y in zip(a,b))==7
 # All rendering edits are immediate operands in live77_draw.
 for before,after in [('a56748780030487800402f3c44507ef8','a5674878002d487800402f3c44507ef8'),
                      ('42a742a7a36748780037487800272f3c4028c824','42a742a742a748780036487800122f3c4028fa9c')]:
  pat=bytes.fromhex(before)
  assert a.count(pat)==1
  a=a.replace(pat,bytes.fromhex(after))
 assert a==b
 main,libs=platform.split(b)
 # Native 1.11 view constructor (font object at +516) and pattern name draw.
 def check(addr,s):
  code=bytes.fromhex(s)
  assert main[addr-0x40000400:addr-0x40000400+len(code)]==code
 check(0x40061000,'41f944507eb023480204')
 check(0x4005dbea,'724092872f01487800122f002f024eb9401153f4')
 check(0x4028fa9c,'000000060000000a')
 for f in ('symbols.json','env.json','meter.bin','lpg.bin'):
  assert (PRE/f).read_bytes()==(Path('../benchmarks/op4/hw41')/f).read_bytes()
 print('Only 7 bytes in ColdFire changed. Stock pattern font, x=18, y=54, left aligned. TRACKS caption y=45. Same DSP, control logic and symbols as HW87. PASS')
if __name__=='__main__':verify_delta(BUILD)
