from lab97 import *
for a in range(1,160):
 p=0x468fffcc+60*a
 if rd(p+4)==89 or (rd(p+16)==0x4000 and rd(p+12)==0x7f00 and a<68):
  print(a,[hex(rd(p+j*4))for j in range(10)],bytes(u.mem_read(rd(p+48),9)))
