from ana_test import *
import drum_layout as dr,sys,ana_test
k=int(sys.argv[1])
orig=h.set_mnm
def controls(t,p):
 orig(6,p);h.mem.put(M.FRAME+148,5)
h.set_mnm=controls
w.slots=dr.slots;w.raw=dr.raw
new=mem
old=sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw63/op4.bin').read_bytes())
ref=sharcldr.LoadedMemory.from_stream(Path('../builds/HW63/checks/unoptimized.bin').read_bytes())
def test(f=0,g=0,stream=new,n=10):
 v=dr.defaults[0].copy()
 v[1]=k;v[5]=f;v[14]=g;v[7]=85;v[2]=80
 ana_test.mem=stream
 x,_=play(stream,v,n,trigs=(0,8))
 assert max(map(abs,x))<1 and all(map(math.isfinite,x))
 return x
a=test();assert a==test(stream=old)
b=test(127,0);d=test(0,127);e=test(127,127)
assert len(set(tuple(x) for x in (a,b,d,e)))==4
assert e==test(127,127,ref)
if k==3:assert test(64,0) not in [a,b]
print(k,'neutral identical, F/G active and optimized PCM identical PASS')
