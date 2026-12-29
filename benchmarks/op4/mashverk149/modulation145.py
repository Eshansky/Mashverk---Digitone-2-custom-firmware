from testcf145 import *
from live136 import tables
print((y/'stage/SHA256SUMS').read_text())
tables();prep()
for t in range(1,5):
 for k,v in ((66,22),(67,64),(68,64),(69,64),(90,96)):half(snd(t)+20+k*2,v<<8)
 call(env['select97'],snd(t),0,8)
 for k,v in enumerate((0,80,32,64,0,100,12,64)):val(t,120+k,v)
 for L,d in enumerate((43,67,127)):
  u.mem_write(snd(t)+22+16*L,struct.pack('>8H',112<<8,4<<8,64<<8,d<<8,(t-1)<<8,0,1<<8,80<<8))
 val(t,104,68);val(t,108,90);val(t,101,5);val(t,102,32);val(t,103,10);val(t,105,0);val(t,107,0)
 hit(t,full=True)
a=[tick() for _ in range(1150)]
for h in range(4):
 for k in (3,7,18,8):
  v=[s[h][k]for s in a]
  print(h,k,min(v),max(v))
  assert 0<=min(v)<max(v)<=127
print('PASS three LFOs on WIDTH, FLTR, COMP MIX and Mod Envelope on resonance')
for t in range(1,5):
 for L in range(3):half(snd(t)+22+16*L+6,0)
 val(t,108,64)
arm(0,30);tick()
hit(1,flags=0x7801,locks=[(67,19<<8),(90,84<<8)],full=True)
r=tick()
assert [q[4]for q in r]==[8400,9600,9600,9600] and [q[7]for q in r]==[19,64,64,64],r
print('PASS lock without a note, no gate or cross modulation')
