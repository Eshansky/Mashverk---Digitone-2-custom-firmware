from test144 import *
setup136();tables();put(SH+56,0);call(env['env_tick'])
poll(False);call(env['select97'],snd(1),0,0)
print('tag',row(snd(1))[8:])
for i,v in [(8,7<<8),(9,2<<8),(10,0),(11,0),(12,127<<8),(14,1),(15,127<<8),(16,0xf0)]:
 call(env['ext_set'],snd(1),i,v)
print('pulse',row(snd(1))[8:])
vol=[]
for i in range(260):
 pack136()
 assert rd(CTRL+4)==1 and rd(CTRL+48)==0
 vol.append(rd(CTRL+24))
print('Pulse Gate at depth 127 trim min/max',min(vol),max(vol))
assert min(vol)==0 and max(vol)==11000
for i in range(20):
 put(0x80005218,2)
 pack136()
 assert rd(CTRL+24)==rd(CTRL+28)==0
print('PASS Pulse Gate, track mute')
