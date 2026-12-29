from kick52_test import *
import kick52_layout as k
for pe,dec,hold,cv,be,bd in [(127,16,0,64,127,16),(85,8,2,0,0,16),(42,8,0,127,64,0),(0,0,0,64,64,0),(127,0,3,64,64,0)]:
 t=[64,0,pe,dec,0,hold,cv,127,0,0,0,0,0,0,be,bd]
 x=run(t,12)
 phase=0;errors=[]
 for i,s in enumerate(x):
  age=i-1440*hold/127
  dur=48*k.ms[dec];tail=96*k.ms[bd]
  bend=(be-64)*2/(63 if be>64 else 64)
  if age<0:q=pe*6/127
  elif age<dur:
   u=age/dur;r=1-u
   r+=(u-u**4)*(cv-64)/63 if cv>=64 else (r-r**4)*(cv-64)/64
   q=bend+(pe*6/127-bend)*r
  else:q=bend*(1-(age-dur)/tail) if age-dur<tail else 0
  # Match the 1/16 octave interpolation of the shared SHARC exp2 table.
  j=math.floor(q*16);frac=q*16-j
  freq=50*((1-frac)*2**(j/16)+frac*2**((j+1)/16))
  assert abs(freq/(50*2**q)-1)<.00024
  phase+=freq/48000
  errors.append(abs(s-.49*math.sin(phase*math.tau)))
 print(pe,cv,be,max(errors),flush=True)
 assert max(errors)<.00025
