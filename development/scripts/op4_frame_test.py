from op4_test import *
v=(out/'shape-probe.bin').read_bytes()
frame=(out/'shape-frame.bin').read_bytes()
for i,(slot,*_) in enumerate(params):
 assert struct.unpack_from('>H',frame,2*(slot-25))[0]==packed(i,v),i
x,steps=play(mem,v,2,frame=frame)
# Saw at 1/4 cycle = -0.5, mixed at 1/4 gain.
assert abs(x[0]+.125)<1e-5,x[0]
print('ColdFire -> SHARC saw phase 32 first sample',x[0])
