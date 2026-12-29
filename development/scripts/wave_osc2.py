"""OSC2 phase-aligned 15-harmonic shapes and 128 DET positions."""
import math,struct
def cents(v):
 n=abs(v-64)
 if v==24:return -99
 if v<24:n-=1
 y=max(n,5*(n-20),100*(n-39))
 return -y if v<64 else y
def expand(bank):
 assert len(bank)==8704
 a=bytearray(bank)
 # Rows 0 and 1 are never read from banks 1..3. The boot loader emits zero fills.
 for i in [2048,4096,6144]:a[i:i+256]=bytes(256)
 for kind in range(4):
  coeff=[(int(h==1),math.sin(math.pi*h/2)/h**2,1/h,(h%2)/h)[kind] for h in range(1,16)]
  gain=.46/math.sqrt(sum(x*x for x in coeff))
  for k in range(32):
   a+=struct.pack('<f',gain*sum(v*math.sin(math.tau*k*h/32) for h,v in enumerate(coeff,1)))
 return bytes(a)
