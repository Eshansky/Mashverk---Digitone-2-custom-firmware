from test144 import *
from testcf145 import hit
import inspect
body=inspect.getsource(scenario)
body=body.replace("  loads.append(x.go","  prev=rd(SH);transmit(x,j);ok+=rd(SH)-prev\n  loads.append(x.go").replace("  ok+=rx(x,j)","")
body=body[:body.index('  if seq and 103')]+'''  if seq and j==103:hit(1,full=True)
  if seq and j==128:hit(1,flags=0x7801,locks=[(90,17<<8)],full=True)
  if seq and j==150:hit(1,full=True)
'''+body[body.index('  fbuf='):]
body=body.replace("assert len(pair)==2,","assert len(pair)==0,")
body=body.replace(" hist=[];loads=[];ok=0"," half(snd(1)+20+85*2,0);half(snd(1)+20+81*2,0)\n hist=[];loads=[];ok=0")
exec(body)
z=scenario('gate',pan=0,seq=True)
for l,h,want in [(25,53,1),(85,99,0),(114,123,1),(135,145,0),(155,167,1),(194,225,1)]:
 assert bool(np.max(abs(z[l:h,2]))>1.e-10)==bool(want),(l,h,np.max(abs(z[l:h,2])))
print('PASS THRU 0 -> GATED 0 -> THRU 0')
a=scenario('BUS')
assert not np.any(a[:,2,0]) and np.any(a[:,2,1])
d=scenario('no BUS',control=True)
assert not np.any(d[:,1])
print('PASS stereo, silent direct track and controlled return')
for t in (1,2,6):
 z=scenario('Follower '+str(t),follow=t)
 delta=np.max(np.abs(z[:,2]-a[:,2]))
 print('delta',t,delta)
 if t==1:assert delta>1e-6
print('PASS follower')
