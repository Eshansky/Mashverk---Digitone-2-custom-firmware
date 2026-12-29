from rig import *
from survey import scan,req,PAGES,FIRST,STOP,KEY
g=Rig()
print('EMULATED DRIVE ONLY. Fake capacity, injected data.')
for n in (0x500,0xfffe,0xfffffffe):assert g.ask(0x7c,KEY+be(n))[0]==0
assert g.ask(0x7c,b'not-probe') is None and not g.disk
g.wr(0x4461b68c,0)
assert g.ask(0x7c,req(0))[0]==0 and not g.disk
g.wr(0x4461b68c,1);g.wr(0x4461b6b0,STOP-1)
assert g.ask(0x7c,req(0))[0]==0 and not g.disk
g.wr(0x4461b6b0,48340992)
g.mode='error'
assert g.ask(0x7c,req(0))[0]==0
g.mode='mixed'
assert g.ask(0x7c,req(0))[-12:]==be(125,1,2)
g.mode='sentinel'
g.disk.clear()
results=scan(g.ask,0)
assert results==(PAGES*128-1,0,1,1151,0x5dc000),results
assert g.disk==list(range(FIRST,STOP,128))
print('PASS all 1280 reads bounded. A single nonzero byte at one test location was detected.')
