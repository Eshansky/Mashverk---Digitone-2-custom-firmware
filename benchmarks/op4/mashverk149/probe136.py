from frames136 import *
setup136()
print('snd',hex(snd(0)),hex(rd(0x800052a8)))
for i in (0,1,6,18,19):
 print(i,[call(0x400dc02a,k,i,0)for k in (32,43,67,89,90)])
for k in [90,67,32,89]:
 val(0,104,k);val(0,107,2);val(0,108,0);val(0,101,0);val(0,103,63)
 half(SH+10,8192);addr=FR136+168+2*k
 half(addr,0x6000);pack136()
 print('target',k,r16(addr),hex(rd(SH+8)),row(snd(0))[:8])
