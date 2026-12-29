from op4_test import *
def check(state):
 def read(i):return word(state,dsp.MNM_RENDER_DM+i*4)
 def val(i):return struct.unpack('<f',struct.pack('<I',read(i)))[0]
 hz=[val(60+i*10)*48000 for i in range(4)]
 print('panel',d,'stored',raw(4,d)>>8,'decoded',read(4),'Hz',hz,'FIN',fin,flush=True)
 assert read(4)==d and (hz[0]==hz[1])==(d==64 and fin==64)
 assert hz[2]==hz[3] and abs(hz[2]-440)<.001
for d,fin in [(54,64),(62,64),(64,64),(65,64),(54,74),(64,54)]:
 v=bytearray(patch);v[4]=d
 for i in range(4):
  v[8+i*8:11+i*8]=bytes([int(i>=2),87 if i>=2 else 3,fin if i==1 else 64])
 play(mem,v,1,inspect=check)
