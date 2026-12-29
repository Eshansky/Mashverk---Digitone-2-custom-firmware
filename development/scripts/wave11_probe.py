from op4_coldfire import *
u.mem_write(kit+52+222,bytes([2]))
for i in [238,256]:
 a=0x401f7f94+60*i
 print(i,[hex(rd(a+4*k)) for k in (1,5,7,8,9,10,11,12,13)])
for i in (238,):
 f=rd(0x401f7f94+60*i+52)
 if not f:continue
 for x in (0,0x7f00,0x4001,0x4002,0x4003,0x4005,0x4008,0x3fff,0x3ffe,0x3ffd,0x3ffb,0x33e0):
  try:
   call(f,x,0x80060000)
   print(i,hex(x),bytes(u.mem_read(0x80060000,12)).split(bytes(1))[0])
  except Exception:break
from wave_frame import *
for x in [16384,16387,16512,16381]:
 print('Setter x',x)
 rec=w.ids[8]
 call(0x40037b74,ps,rec,x,0,0,1,1)
 print('read',call(0x4003713c,ps,rec),frame()[w.slots[8]-25])
 u.mem_write(snd+20+2*w.slots[8],struct.pack('>H',x))
 print('direct',call(0x4003713c,ps,rec),frame()[w.slots[8]-25])
