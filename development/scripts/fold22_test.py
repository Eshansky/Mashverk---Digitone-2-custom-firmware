from ana_test import *
import wave_layout as a
w.slots=a.slots;w.raw=a.raw
orig=h.set_mnm
h.set_mnm=lambda t,k:orig(7,k)
def audio(v):
 x,t=play(mem,v,3)
 assert all(math.isfinite(z) and abs(z)<=.941 for z in x)
 return tuple(x)
z=a.defaults[:];z[17]=0
dry=audio(z)
assert any(dry)
z[16:22]=[3,0,127,0,127,127]
assert audio(z)==dry
z[17]=95
wet=audio(z)
assert wet!=dry
z[22:]=[127,1,3]+[127]*7
assert audio(z)==wet
print('FOLD bypass, wet, ignoring MIX/RTE and former filter OK')
