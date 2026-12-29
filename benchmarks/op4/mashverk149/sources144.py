from live136 import *
setup136();tables();put(SH+56,0);call(env['env_tick'])
poll(False)
for tr in range(16):
 if tr!=1:u.mem_write(snd(tr)+222,bytes([4 if tr==3 else 20 if tr==0 else 21]))
u.mem_write(snd(1)+86,bytes([71,66,33,254,(254+17*255+53)&127,255]))
pack136(busy=65535)
address=0x4689f200
assert rd(address+4)==1 and rd(address+8)==0xfff5,hex(rd(address+8))
print('PASS group with STRING and LOGIC even when busy. No MIDI or self-route.')
put(0x8000521c,1);pack136(busy=65535);assert rd(address+24)==0
put(0x8000521c,2);pack136(busy=65535);assert rd(address+24)==11000
print('PASS solo trim')
