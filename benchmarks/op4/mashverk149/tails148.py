"""Measure a single short unison-free pulse and its actual FX returns using a saved master setup."""
from scene148 import *
from sharc114 import capture
from candidate129 import syx
assert syx==file
master=struct.unpack('>76H',(y.parent/'g01check/master.bin').read_bytes())
print('Local master controls from G01. Compressor mix 0. Direct stereo output.')
def ring(bus,dub,wash,duration=2400):
 fresh();setup136();tables();put(SH+56,0);call(env['env_tick'])
 x=runner(local127);cap=capture(x.x)
 u.mem_write(snd(1)+222,bytes([19 if bus else 18,0]))
 call(env['select97'],snd(1),0,5)
 for k,v in [(67,127),(68,0),(66,0),(89,64),(90,110),(86,0),(87,0),(88,0)]:half(snd(1)+20+k*2,v<<8)
 for i in range(16):
  put(0x800052a8+4*i,snd(0) if i==0 else 0);put(0x80005220+4*i,int(i==0))
  put(0x80005308+4*i,0 if not i else 0xffffffff)
 half(pat+122196,16);u.mem_write(pat+1701,bytes(32));u.mem_write(pat+76368+256,b'\xff'*256)
 call(rcv['twin_poll'],0);assert rd(SH+56)==2*bus
 put(sysym['live77'],1,65535,0,0,0,0,0,dub,wash,0,0,0,4)
 f=b.e.frame(0,n=1,trig=False,note=57);b.setup(f,0)
 f.put(2646,0x4000);f.put(2644,0);f.put(2682,1);f.put(2650,0)
 for k in range(25,70):f.put(0x9c8+2*k,{67:0,40:256}.get(k,master[k]))
 f.header(148,0,18);f.header(180,0,0);f.put(212,65535);f.put(214,0)
 for s,v in zip(b.ly.slots,b.ly.initial):f.param(0,s,int(v*256))
 for k,v in {81:0,82:127,83:0,84:127,85:0,89:64,90:90,86:0,87:0,88:0}.items():f.param(0,k,v<<8)
 out=[];maxcpu=0
 for j in range(duration):
  if j<180:
   for v in (34,36,38,40):f.put(v,0)
   if j==90:f.trigger(0,masks=(34,38,40))
   if j==150:f.trigger(0,masks=(36,))
   if j==166:f.header(116,0,0);f.param(0,90,0)
   u.mem_write(FR136,np.frombuffer(f.to_bytes(),dtype='<u2').astype('>u2').tobytes())
   call(env['env_tick']);call(env['transport77'])
   pkt=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2').astype('<u2').tobytes()
   transmit(x,j)
  maxcpu=max(maxcpu,x.go(pkt)*100/P)
  if 12<j<180:assert x.r(META)==bus
  assert not (x.r(b.G.SKIPMASK)|x.r(b.G.BLOWN_COUNT))
  out.append(cap.pop().copy())
 z=np.abs(np.array(out)).reshape(duration,-1).astype(float)
 print('bus',bus,'DUB',dub,'WASH',wash,'master peak',z.max(),'tail 200/800/1600/2200',*[round(z[j:].max(),7) for j in (200,800,1600,2200)],'max load',round(maxcpu,2))
 assert np.isfinite(z).all() and z[200:].max()>1e-6
 return z
for d,r in [(127,0),(0,127),(127,127)]:
 a=ring(0,d,r);q=ring(1,d,r)
 def diff(offset,metric):
  return 20*np.log10(metric(q[offset:])/metric(a[offset:]))
 print('master Δ dB',round(diff(0,np.max),4),'tail Δ peak',round(diff(200,np.max),4),'tail Δ RMS',round(diff(200,np.linalg.norm),4))
 assert abs(diff(0,np.max))<1 and abs(diff(200,np.linalg.norm))<1.0 and q[1800:].max()<q[200:900].max()
print('Tails PASS')
