from op4_test import *
from op4_filter import coeff,frequency
for v in range(128):
 a,b,c=coeff(v)
 assert abs(c)<1
 if v==64:continue
 import cmath
 z=cmath.exp(-2j*math.pi*frequency(v)/48000)
 assert abs(abs((a+b*z)/(1-c*z))-2**-.5)<1e-10
print('128 stable responses, all active cutoffs at -3dB',flush=True)
v=bytearray(patch)
v[:8]=bytes([7,0,1,0,64,100,64,0])
for i in range(4):v[8+8*i:16+8*i]=bytes([1,87,64,100 if i==0 else 0,0,0,85,127])
v[40:44]=bytes(4)
ref=play(mem,v,3)[0]
for k in (0,30,95,127):
 v[44]=k
 x=play(mem,v,3)[0]
 a,b,c=coeff(k);yp=xp=0;err=0
 for sample,actual in zip(ref,x):
  y=a*sample+b*xp+c*yp
  err=max(err,abs(y-actual));xp=sample;yp=y
 print('cut',k,frequency(k),'max error',err,'peak',max(map(abs,x)),flush=True)
 assert err<2e-6
v[0]=0;v[44]=64;v[19]=110;v[41]=2
bypass=play(mem,v,3)[0]
v[45]=0
low=play(mem,v,3)[0]
assert max(abs(x-y)for x,y in zip(bypass,low))>.05
print('LP on B changes A through FM',flush=True)
