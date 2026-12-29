from live105 import *
initialize()
def send(i,k,delta):call(env['collect105'],i,0,k,delta&0xffffffff)
def off(t):return 0x80005e60+168+146*t+180
# Each pair compares a modulated parameter with the same manually set value.
keys=[109,110,111,112,113,116]
for i in range(16):
 val(i,109,6);val(i,110,5);val(i,111,6);val(i,112,5);val(i,113,50);val(i,116,100)
 for lane in range(16,20):call(env['ext_set'],snd(i),lane,0xf0b0)
for j,k in enumerate(keys):
 val(2*j,k,0 if k!=110 else 1)
 val(2*j+1,k,[7,16,127,127,127,127][j])
half(0x80005e60+34,65535)
for b in range(360):
 for j,k in enumerate(keys):send(2*j,k,127*256)
 for t in range(16):half(off(t),0x4000)
 transmit()
 half(0x80005e60+34,0)
 for j,k in enumerate(keys):assert r16(off(j*2))==r16(off(j*2+1)),(b,k,r16(off(j*2)),r16(off(j*2+1)))
print('All six Pulse Gate controls with modulation against matching manual settings, 360 blocks PASS')
for i in range(16):
 call(env['select97'],snd(i),0,1)
 val(i,119,64);val(i,101,0);val(i,102,6);val(i,103,50);val(i,105,12);val(i,104,119);val(i,108,80)
keys=[101,102,103,105,108]
for j,k in enumerate(keys):
 val(2*j,k,0 if k!=108 else 64)
 val(2*j+1,k,32 if k!=108 else 96)
for b in range(350):
 for j,k in enumerate(keys):send(2*j,k,32*256)
 half(0x80005e60+34,65535 if b==0 else 0)
 half(0x80005e60+36,65535 if b==170 else 0)
 w=transmit()
 for j,k in enumerate(keys):assert w[2*j]==w[2*j+1],(b,k,w)
print('All five Mod Env controls, gate-on, decay, release to Freq Shift, 350 blocks PASS')
