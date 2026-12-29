from ana_test import *
import drum_layout as dr,sys
k=int(sys.argv[1])
orig=h.set_mnm
def controls(t,p):
 orig(6,p);h.mem.put(M.FRAME+148,11)
h.set_mnm=controls
w.slots=dr.slots;w.raw=dr.raw
def test(f=0,snap=0,noise=45,body=58,bend=28,time=30,n=5):
 v=dr.defaults[1].copy()
 v[1]=k;v[5]=f;v[14]=snap;v[8]=noise;v[7]=body;v[3]=bend;v[4]=time;v[12]=0
 states=[]
 def cap(st):
  states.append([struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+512+4*i)))[0] for i in (13,14,15)])
 x,_=play(mem,v,n,capture=cap)
 assert max(map(abs,x))<1 and all(math.isfinite(a) for a in x)
 assert abs(states[-1][1]-.994**(32*n))<.0001,states
 return x,states
a,st=test();b,st2=test(127)
print(dr.snare_f[k],max(abs(i-j) for i,j in zip(a,b)),st[-1],st2[-1],flush=True)
assert a!=b
assert a!=test(snap=127)[0]
assert test(noise=0)[0]==test(noise=0,snap=127)[0]
if k==0:assert test(noise=0)[0]==test(127,noise=0)[0]
if k==1:
 assert test(bend=0,time=0)[0]==test(bend=0,time=127)[0]
 assert abs(st[-1][0]*300-166)<.01 and abs(st2[-1][0]*300-47)<.01
if k==2:assert test(noise=0,body=0)[0]!=test(127,noise=0,body=0)[0]
if k==3:assert test(body=0)[0]==test(127,body=0)[0] and st2[-1][2]<.25
print('F and SNAP PASS')
