from wave_test import *
def case(a,s,r,off,n,trigs=(0,)):
 v=w.defaults.copy();v[24:]=[3,100,0,0,a,0,s,r]
 z=[];x,steps=play(mem,v,n=n,off=off,trace=z,trigs=trigs)
 print(a,s,r,off,[round(t[0],5) for t in z],flush=True)
 assert all(0<=u<=1 for t in z for u in t) and any(x)
 return [t[0] for t in z]
z=case(0,64,0,{2:2,7:1,8:1},11)
assert abs(z[0]-32/36)<.001 and z[1]>z[0]-0.3 and abs(z[6]-64/127)<.01
assert abs(z[7]/z[6]-2/3)<.001 and abs(z[8]/z[6]-1/3)<.001 and z[9]<.0001
z=case(16,127,0,1,5)
assert abs(z[1]/z[0]-2/3)<.001 and z[4]==0
z=case(0,127,48,{2:1,3:1},5,(0,3))
assert z[2]>.99 and abs(z[3]-32/36)<.001 and z[4]==1
print('Note-off in attack / sustain, independent voice mask, repeated off and retrigger OK')
