from west_frame import *
u.mem_write(snd+223,bytes([6]))
for v in [0,1,32,64,96,126,127]:
 call(0x40037b74,ps,331,v<<8,0,0,1,1)
 frame()
 actual=int.from_bytes(u.mem_read(0x80005e60+168+2*66,2),'big')
 print('DAMP',v,actual)
 assert actual==v<<8
print('DAMP transport OK')
