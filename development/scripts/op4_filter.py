"""One-pole LP / bypass / HP, bilinear transform, fs = 48 kHz."""
import math,struct
def frequency(v):
 if v==64:return 0
 return round(20*1000**(v/63 if v<64 else (v-65)/62))
def coeff(v):
 if v==64:return 1.,0.,0.
 k=math.tan(math.pi*frequency(v)/48000)
 a=(k if v<64 else 1)/(1+k)
 return a,a if v<64 else -a,(1-k)/(1+k)
bank=b''.join(struct.pack('<fff',*coeff(v)) for v in range(128))
