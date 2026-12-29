"""Test a live page instance walking between four effects without committing stale selection."""
from lab97 import *
exec((y/'newui.py').read_text().split('for m,(name,params)')[0])
def switch(a):
 u.mem_write(ps+1026,struct.pack('>I',a))
 u.ctl_remove_cache(ps+1024,ps+1032)
def jump(k):
 press(right)
 for _ in range(4):turn(9,-1)
 for _ in range(k):turn(9,1)
def active():
 n=row(snd)[13]
 return 1 if n&0x8000 else {4:2,7:3}.get(n>>12,0)
def choose(k):
 jump(k);press(yes)
 assert active()==k
other=snd+1163
hold=row(other)
signatures=set()
for a in range(4):
 choose(a)
 for tr in range(16):
  u.mem_write(0x42431a6c,bytes([tr]))
  jump(a)
  assert not any(ids())
  fields=pixels(handler())
  title=frozenset((x,k) for x,k in fields if k>=57)
  assert any(x in range(104,126) for x,k in title)
  signatures.add(title)
  press(no)
  assert active()==a
 u.mem_write(0x42431a6c,b'\0')
 for b in range(4):
  before=row(snd)
  jump(b)
  for enc in range(1,9):turn(enc,1)
  press(no)
  assert row(snd)==before
  jump(b)
  switch(other)
  press(yes)
  assert row(other)==hold and row(snd)==before
  switch(snd)
  ids()
  choose(b)
  if a==b:assert row(snd)==before
  choose(a)
  assert row(other)==hold
 print('Completed machine',a)
assert len(signatures)==16,len(signatures)
print('16 distinct track headers, 64 displays, 16 menu pairs, YES/NO, held choices across track switch, DATA and A-H isolation PASS')
