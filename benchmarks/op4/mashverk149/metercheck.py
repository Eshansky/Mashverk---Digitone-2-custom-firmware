from bench135 import *
from dnfw.sampler import machines as SM
x=setup135()
for b in range(55):
 c,v,skip=play(x,b,[18,18],srcpan=127,tr=[7,13]+list(range(2,16)))
 packet=[x.r(SM.LINK_BUF+4*j)for j in range(64)]
 if b in [0,2,5,8,21,54]:print(b,c,[hex(i) for i in packet[:17]],max(abs(floats(x,0x258f68+7*256,64))),flush=True)
 assert skip==0
 if b>15:
  assert 0<packet[8]<32768 and packet[8]==packet[14]
  assert packet[1]>=32768 and packet[2]>=32768
  assert not any(i&32767 for j,i in enumerate(packet[1:17])if j not in (7,13))
print('PASS telemetry, track/voice separation')
