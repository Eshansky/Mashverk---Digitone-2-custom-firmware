from bench135 import *
import frame48,inspect
print(frame48.__file__,inspect.getsource(frame48.fetch))
for control in (False,True):
 x=setup135()
 for b in range(730):
  src=0 if control or b<48 or b>=624 else 15
  c,v,s=play(x,b,[18,19],source=src,width=127,srclev=0)
  if b in (26,47,49,68,90,144,292,512,620,624,630,640,652,671,729):print(control,b,src,v,x.r(MAP+4),x.r(MAP+12),max(abs(floats(x,0x258f68+256,64))),flush=True)
