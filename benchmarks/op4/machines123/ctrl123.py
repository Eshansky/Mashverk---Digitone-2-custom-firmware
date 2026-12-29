from live105 import *
initialize()
for m in [6,7]:
 for t in range(16):
  call(env['select97'],snd(t),0,m)
  for j in range(8):val(t,120+j,0 if j==4 and m==7 else 64)
 stored=[row(snd(i)) for i in range(16)]
 for q in [31,127,0]:
  words=[]
  for phase in range(8):
   for t in range(16):call(env['collect105'],t,t%3,120+(t%8),((q if t<8 else -q)<<8)&0xffffffff)
   words.append(transmit())
  for t in range(16):
   w=[64]*8
   w[t%8]=min(127,64+q) if t<8 else max(0,64-q)
   if m==7:
    n=12+(w[0]*w[0]*14400)//16129
    w[0]=n&127;w[4]=n>>7
   a=[words[(j+1)%8][t]&127 for j in range(8)]
   assert all((p[t]&0xf080)==(0x6000 if m==6 else 0x6080) for p in words)
   assert a==w,(t,a,w,words[0][t])
  assert stored==[row(snd(i)) for i in range(16)]
 print(m,'all knobs, sync excluded, min max and zero, 3 lanes PASS')
