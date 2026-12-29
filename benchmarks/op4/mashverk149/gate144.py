from test144 import *
import inspect
body=inspect.getsource(scenario)
body=body.replace("  loads.append(x.go","  prev=rd(SH);transmit(x,j);ok+=rd(SH)-prev\n  loads.append(x.go").replace("  ok+=rx(x,j)","")
body=body.replace("assert len(pair)==2,","assert len(pair)==(2 if seq and 70<=j<174 else 0),")
exec(body)
z=scenario('gate',pan=0,seq=True)
for l,h,want in [(25,53,1),(85,99,0),(114,126,1),(151,166,0),(194,225,1)]:
 assert bool(np.any(z[l:h,2]))==bool(want),(l,h,np.max(abs(z[l:h,2])))
print('PASS THRU 0 voices -> GATED 2 voices -> THRU 0')
a=scenario('BUS')
assert not np.any(a[:,2,0]) and np.any(a[:,2,1])
d=scenario('no BUS',control=True)
assert not np.any(d[:,1])
print('PASS stereo, silent direct track and controlled return')
