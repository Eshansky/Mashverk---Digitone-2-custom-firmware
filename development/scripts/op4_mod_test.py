from op4_test import *
v=bytearray(patch);v[0]=7
m=(out/'mod.bin').read_bytes()
base=play(mem,v,3)[0]
for j in range(3):
 x=v.copy();x[11+8*j]=m[11+8*j]
 y=play(mem,x,3)[0]
 delta=max(abs(a-b) for a,b in zip(base,y))
 assert delta>0
 print('LFO',j+1,'peak delta',delta,flush=True)
assert play(mem,m,3)[0]!=base
