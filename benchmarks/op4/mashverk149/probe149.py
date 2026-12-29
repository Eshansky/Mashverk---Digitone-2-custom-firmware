from scene148 import *
from chain145 import ST,FX,LUT
print('Testing',file)
def turn(j):
 v=min(127,max(0,j-12))
 half(snd(1)+20+76*2,v<<8)
 half(snd(1)+20+77*2,127<<8)
 half(snd(1)+20+78*2,0)
 if j in [12,14,22,51,140]:print('j',j,'prev ctrl',hex(rd(CTRL+8+4*9)))
 return (0,(0,0,0,0))
a,z,c=run(1,0,frames=155,ctl=turn)
print('final',a[-1,2,:8])
