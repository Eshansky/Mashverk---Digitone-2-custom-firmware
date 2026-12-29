from scene148 import *
from candidate129 import syx,load
from dnfw.mods import platform
from dnfw.image import bootstream as bs
assert file==syx
f=load(syx.read_bytes()).container
old=load((y.parent/'mashverk147/stage/DN2-HW147-OS1.11.syx').read_bytes()).container
for i in [2,4,5,8]:assert f.find(i)==old.find(i)
assert (y/'twin.bin').read_bytes()==(y.parent/'mashverk147/twin.bin').read_bytes()
assert f.find(7).unpack()==local127.dsp and f.find(3).unpack()==(y/'cf.bin').read_bytes()
print('Same recovery, updater, metadata and storage receiver. DSP deltas:')
d0=old.find(7).unpack();d1=f.find(7).unpack()
diff=[j for j,(x1,x2) in enumerate(zip(d0,d1)) if x1!=x2]
assert len(d0)==len(d1) and len(diff)==12
h,=[h for h in bs.walk(d1).blocks if h.target==0x20093c00]
assert min(diff)>=h.offset and max(diff)<h.end
print('Three gain constants only:',diff)
def rms(a):return np.sqrt((a**2).mean())
def wet(a):return a[32:,3:5]
def db(a,b):return 20*np.log10(rms(a)/rms(b))
for v in (32,64,96,127):
 k=(0,0,v,v)
 d,_,_=run(0,1,k)
 s,_,_=run(1,1,k)
 g,q,_=run(1,2,k)
 both,r,_=run(1,3,k)
 assert np.array_equal(wet(s),wet(d))
 assert np.array_equal(wet(both),wet(g)) and np.array_equal(q,r)
 assert np.array_equal(both[:,0],d[:,0])
 assert max(abs(both[32:,2]-d[32:,1]).flat)<1e-6
 assert not q[:,0:2].any() and 0<q[-1,2]<=v and np.all(np.diff(q[:,2])>=0) and np.max(np.diff(q[:,2]))<=5
 diffdb=db(wet(both),wet(d));print('single BUS relative to source at',v,round(diffdb,4),'dB')
 assert abs(diffdb)<0.6
a,_,_=run(4,31)
assert np.allclose(wet(a),4*wet(g),atol=2e-7)
print('Parallel sends scale exactly with parallel mix, source addition absent.')
dry=(0,0,0,0)
base=(27,43,54);ret=(67,78,84)
r,static,_=run(1,3,dry,base=base,ret=ret)
assert (static[-1]==[27,43,67,78,84]).all()
for k in (2,3):
 def change(j):
  return (3 if j<55 else 0,tuple(127 if (j>12 and h==k) else 0 for h in range(4)))
 a,q,_=run(1,3,frames=110,base=base,ret=ret,ctl=change)
 assert np.all(q[:,:2]==[27,43]) and np.all(q[85:]==static[-1]) and q[50,k]>120
 assert (q[:,5-k]==static[-1,5-k]).all()
 assert np.max(abs(np.diff(q[:,k])))<=5
 print("untouched dry and second send, max errors",k,abs(a[32:65,2]-r[32:,2]).max(),abs(a[32:65,6-k]-r[32:,6-k]).max())
 assert np.array_equal(a[32:65,2],r[32:,2]) and np.array_equal(a[32:65,6-k],r[32:,6-k])
 print('DUB' if k==2 else 'WASH','return & other send preserved; ramp and reset PASS')
def move(j):return (1 if j<50 or j>=100 else 3,(0,0,127,127))
a,q,c=run(1,1,frames=146,ctl=move)
assert (q[45,:4]==[126,126,0,0]).all() and (q[90,:4]==[0,0,126,126]).all() and (q[-1,:4]==q[45,:4]).all()
assert q[:,:4:2].sum(axis=1).max()<=127
for f1,t in ((-63,0),(63,0),(0,-63),(0,63),(-37,52)):
 perf=(f1,t,0,0)
 s,_,_=run(0,1,perf)
 a,_,_=run(1,3,perf)
 assert (a[:,0]==s[:,0]).all() and not wet(a).any()
 assert np.allclose(s[32:,1],a[32:,2],atol=1e-6)
assert not wet(run(1,3,muted=2)[0]).any()
a,z,c=run(4,31,(44,63,127,127),n=16,frames=190)
assert np.max(abs(a[32:,3:5]))<0.29*np.max(abs(a[31:,0]))
print('Stress 16 voices + 4 parallel BUS, max DUB/WASH, FILT +44 TAIL +63, mean',np.mean(c[32:]),'peak',np.max(c),'skip 0')
print('PERFORM PASS')
