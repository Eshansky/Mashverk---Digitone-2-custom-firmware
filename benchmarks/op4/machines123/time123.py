from live105 import *
initialize()
for t in range(16):
 call(env['select97'],snd(t),0,7)
for bpm in [60,90,120,132,145,165,240]:
 half(0x80005e60+216,bpm*120)
 for typ in range(2):
  for t in range(16):val(t,124,typ)
  for i in range(8):
   for t in range(16):val(t,120,t+16*i)
   cmds=[transmit() for a in range(8)]
   for t in range(16):
    cmd=[p[t] for p in cmds]
    assert all((x&0xf080)==0x6080 and ((x>>9)&7)==a for a,x in enumerate(cmd))
    actual=4*((cmd[1]&127)+128*(cmd[5]&127))
    n=16*i+t
    if typ:
     fraction=[1/32,1/16,1/12,1/8,1/6,1/4,1/3,1/2,2/3,3/4,1,1.5][n*12//128]
     target=min(65532.,48000*60*fraction/bpm)
     assert abs(actual-target)<=2.0001,(bpm,typ,t,i,actual,target)
    else:assert actual==48+4*(n*n*14400//16129)
print('7 tempi, SYNC off / on, all 128 TIME positions, 1792 frame decodes PASS')
