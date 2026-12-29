from profile143 import *
def check143():
 import wave_dsp
 x=Run(Old)
 a=wave_dsp.BANK
 z=[(hex(a+i),hex(x.r(a+i))) for i in range(0,9216,4) if x.r(a+i)]
 print(len(z),z[:6],z[-4:])
 for j in range(40):x.go(packet143(20 if j%2 else 21,j,16))
 z=[(hex(a+i),hex(x.r(a+i))) for i in range(0,9216,4) if x.r(a+i)]
 print(len(z),z[:6],z[-4:])
check143()
