"""Compare the packed startup DSP to the new kernel for all routes at full level."""
from op4_test import *
before=sharcldr.LoadedMemory.from_stream(load(Path('../builds/OP4-startup-emulator-only.syx').read_bytes()).container.find(7).unpack())
for alg in range(12):
 v=bytearray(patch)
 v[0]=alg;v[1]=100;v[2]=alg%4;v[7]=alg%3
 for i in range(4):
  v[11+8*i]=100;v[12+8*i]=0;v[14+8*i]=100
 x,a=play(before,v,3,2)
 y,b=play(mem,v,3,2)
 assert x==y and any(x),(alg,a,b)
 print(alg,'attack/hold/release equal',a,b,flush=True)
