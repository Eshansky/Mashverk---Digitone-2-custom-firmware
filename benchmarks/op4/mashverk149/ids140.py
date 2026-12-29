from lab97 import *
for i in (44,50,51,52,53,60,393,409):
 r=0x468fffcc+60*i
 print(i,[rd(r+h) for h in (0,4,8,12,16,20,36,40,44)],bytes(u.mem_read(rd(r+40),20)))
