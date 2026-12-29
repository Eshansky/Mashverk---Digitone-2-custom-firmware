from lab97 import *
from fx100 import fx
import random
exec((y/'kits97.py').read_text().split('for n in range(10):')[0])
def knobs(a):
 return [call(env['lfo4_on_get'],a,j)>>8&255 for j in range(120,128)]
rng=random.Random(94847)
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob);orig=state();old=state()
 ref=savekit()
 expect=[]
 for t in range(16):
  m=2+(t+n)%2
  a=snd(t)
  call(env['select97'],a,0,m)
  # Synthetic HW74 data also fills unused DEST codes above 108.
  # Confirming another insert clears only those old FX destinations.
  if old[t][3]>>8>=109:
   assert row(a)[3]==0
   old[t][3]=0
  v=[rng.randrange(p[2]+1)for p in fx[m-2][1]]
  for j,val in enumerate(v):call(env['lfo4_on_set'],a,120+j,val<<8,0)
  expect.append(v)
  assert knobs(a)==v
 data=savekit()
 (y/f"kit100-{n}.bin").write_bytes(data)
 assert all((60<=i<5804 and (i-60)%359 in {28,29,354,*[36+8*k+j for k in range(8) for j in [0,1]]})or a==b for i,(a,b) in enumerate(zip(ref,data)))
 loadkit(blob);assert state()==orig
 loadkit(data)
 assert data==savekit()
 for t in range(16):
  assert row(snd(t))[:8]==old[t][:8]
  assert knobs(snd(t))==expect[t],(n,t,knobs(snd(t)),expect[t])
  assert ext(snd(t),13)>>12==(4,7)[(t+n)%2]
print('160 new insert sounds in 10 kits including 1280 controls, MOD, serialized size, neighboring fields and save/load/save match PASS')
for t in range(16):
 a=snd(t);put(0x800052a8+4*t,a)
 call(env['select97'],a,0,0);call(env['select97'],a,0,2+t%2)
for bpm in (94,120,171):
 packets=[]
 for block in range(16):
  u.mem_write(0x80005e60,bytes(2688));put(0x80005e60+216,bpm*120<<16)
  if block%3==1:put(0x80005e60+32,65535)
  call(env['env_tick'])
  vals=[rd(0x80005e60+298+146*i)>>16 for i in range(16)]
  packets.append(vals)
  for i,word in enumerate(vals):
   assert word>>12==(4,7)[i%2]
   assert word>>9&7==block%8
   p=knobs(snd(i))
   if i%2:
    periods=[3,6,8,12,16,24,32,48,64,72,96,144]
    n=min(1023,round(112500*periods[p[0]*12//128]/(120*bpm)))
    p[0]=n&255;p[4]=n>>8
   assert word&255==p[(block+7)%8],(bpm,i,block,word,p)
 print(bpm,[(packets[1][t]&255)+(packets[5][t]&255)*256 for t in [1,3]])
 (y/f'packets-{bpm}.bin').write_bytes(b''.join(struct.pack('>16H',*p) for p in packets))
print('16 independent ColdFire packets, retrigger, tempo scaling, 94/120/171 BPM PASS')
