"""Follow actual insert words on fresh hardware-emulator CF audio interrupts, including reassignments."""
from pathlib import Path
here=Path(__file__).resolve().parent
exec((here/'route97.py').read_text().split('res=[]')[0])
from fx100 import fx
import random
rng=random.Random(100)
knobs=[]
modes=[]
for t in range(16):
 k=2+t%2
 modes.append(k)
 call(env['select97'],sound(t),0,k)
 p=[rng.randrange(x[2]+1) for x in fx[k-2][1]]
 if k==3:p[4]=0
 for j,val in enumerate(p):call(env['lfo4_on_set'],sound(t),120+j,val<<8,0)
 knobs.append(p)
def packet(uid,phase):
 k=modes[uid]
 if not k:return 0
 if k==1:return 0xb053
 p=knobs[uid].copy()
 if k==3:
  L=8+p[0]**2*1000//16129
  p[0]=L&255;p[4]=L>>8
 return (0x4000 if k==2 else 0x7000)|(phase<<9)|p[(phase+7)%8]
sent=[]
for j in range(64):
 if j==21:
  for t in range(0,16,2):put(0x800052a8+4*t,sound((t+4)%16))
 if j in (38,50):
  for i in range(16):
   modes[i]=i%2 if j==38 else 0
   call(env['select97'],sound(i),0,modes[i])
 assert irq(j+3)=='ok'
 w=[frame(t,65) for t in range(16)]
 for t,q in enumerate(w):
  moved=(t%2==0 and j>=21)
  ix=(t+4)%16 if moved else t
  word_expected=packet(ix,((j-21) if moved else j)%8)
  assert (q & (0xfeff if modes[ix]>=2 else 0xffff))==word_expected,(j,t,ix,hex(q),hex(word_expected),hex(par(t)))
  if j==21:assert bool((sent[-1][t]^q)&0x100)==moved
 sent.append(w)
assert not m.fault_report()
(root/'irq100.bin').write_bytes(b''.join(struct.pack('>16H',*line)for line in sent))
print('64 audio IRQs, 1024 voice settings, per-track controls, reassigning 8 owners mid-packet and switching to legacy/disabled PASS')
