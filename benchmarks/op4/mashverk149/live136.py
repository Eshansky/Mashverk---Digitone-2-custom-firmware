"""Use both packaged images and the TDM return packet. Only ordinary sequencer
events and resolved source parameters are injected at the native IRQ boundary."""
from frames136 import *
import json
import bench135 as b
from sharc114 import capture
from dnfw.sampler import machines as SM
import numpy as np
print((y/'stage/SHA256SUMS').read_text(),hashlib.sha256(b.local127.dsp).hexdigest())
sysym=json.loads((y/'cf/hw41/symbols.json').read_text())
rcv=json.loads((y/'symbols.json').read_text())
u.mem_map(0x4e6df000,0x3000)
u.mem_write(sysym['wr_poll'],bytes.fromhex('70004e75'))
def tables():
 for name in ['42c60000','42430000','44640000']:
  path=y/'fresh'/(name+'.bin')
  assert path.exists(),path
  u.mem_write(int(name,16),path.read_bytes())
def poll(hasnote):
 w=pat+1701
 half(pat+122196,16);half(w,0x7801)
 half(w+16,0x381 if hasnote else 0)
 u.mem_write(pat+76368+256,b'\xff'*256)
 if hasnote:
  half(pat+76368+256+16,0)
  u.mem_write(pat+27216,bytes([1,8,60,100,16,0]))
 call(rcv['twin_poll'],0)
 assert rd(SH+56)==2 and rd(SH+52)==(2 if hasnote else 0),(hex(rd(SH+56)),hex(rd(SH+52)))
def rx(x,j):
 tx=SM.TDM_TX+(x.r(SM.TDM_PAGE)&1)*2048
 halfpage=j&1
 buf=np.array([x.r(tx+4*k)for k in range(512)],dtype='>u4')
 if j&1:buf=buf>>8
 u.mem_write(0x4e6df100+halfpage*2048,buf.astype('>u4').tobytes())
 prev=rd(SH);call(sysym['smp_tdm'],halfpage)
 return rd(SH)-prev
def scenario(name,pan=127,follow=0,seq=False,fx=False,control=False):
 setup136();tables();put(SH+56,0);call(env['env_tick'])
 x=b.setup135();cap=capture(x.x)
 u.mem_write(k136+52+222,bytes([18]))
 if control:u.mem_write(snd(1)+222,b'\0')
 if not control:poll(False)
 else:put(SH+40,pat,k136,0,0,0)
 for i in range(16):
  put(0x800052a8+4*i,snd(0))
  put(0x80005220+4*i,0)
 call(env['select97'],snd(1),0,6 if fx else 5)
 if fx:u.mem_write(snd(1)+223,b'\x08')
 val(1,107,follow);val(1,104,90)
 for k,v in [(101,0),(102,0),(103,63),(105,0),(106,0),(108,0 if follow else 64)]:val(1,k,v)
 hist=[];loads=[];ok=0
 for j in range(228):
  if seq and j in (70,174):poll(j==70)
  f=b.e.frame(j,n=1,trig=False,note=57)
  f.header(148,0,18);f.header(116,0,100<<8)
  for slot,z in zip(b.ly.slots,b.ly.initial):f.param(0,slot,int(z*256))
  f.param(0,89,pan<<8)
  if j==6:f.trigger(0,masks=(34,38))
  b.setup(f,j)
  for h in range(16):f.put(2650+h*2,h)
  if seq and 103<=j<=128:
   k=3
   put(0x800052a8+4*k,snd(1))
   f.header(148,k,19);f.header(116,k,100<<8);f.header(180,k,0);f.put(2650+2*k,1)
   f.header(52,k,100<<8);f.header(2,k,60<<8)
   for i in [*range(25,93),*range(95,100)]:f.param(k,i,r16(snd(1)+20+2*i))
   if j==103:f.trigger(k,masks=(34,38))
   if j==128:f.trigger(k,masks=(36,40))
   put(0x80005220+4*k,int(j<128))
  else:put(0x800052a8+12,snd(0))
  fbuf=np.frombuffer(f.to_bytes(),dtype='<u2')
  u.mem_write(FR136,fbuf.astype('>u2').tobytes())
  call(env['env_tick'])
  out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  loads.append(x.go(out.astype('<u2').tobytes())*.00015)
  assert not x.r(b.G.SKIPMASK) and not x.r(b.G.BLOWN_COUNT)
  ok+=rx(x,j)
  pair=np.where(out[74:90]==19)[0]
  if j>8 and not control:assert len(pair)==2,(j,pair,out[22],hex(rd(SH+4)))
  a=np.stack((b.floats(x,0x258f68,64).reshape(2,32),b.floats(x,0x258f68+256,64).reshape(2,32),cap.pop().reshape(2,32)))
  hist.append(a)
  if seq and j in (10,70,74,103,128,134,174,176):
   print(name,j,pair,hex(out[17]),hex(out[18]),out[22],np.abs(a[2]).max(),flush=True)
 a=np.stack(hist).astype(float);assert np.isfinite(a).all()
 print(name,'ack',ok,'DSP',round(np.mean(loads[25:]),2),round(max(loads),2),'peaks',np.max(abs(a),axis=(0,3)).round(6).tolist(),flush=True)
 assert ok>=220
 return a
if __name__=='__main__':
 a=scenario('BUS')
 d=scenario('no BUS',control=True)
 assert not np.any(a[:,2,0]) and np.any(a[:,2,1])
 assert not np.any(d[:,1])
 m=scenario('Envelope Follower',follow=1)
 silent=scenario('No input',follow=6)
 assert np.array_equal(a,silent)
 assert np.array_equal(m[:,0],a[:,0]) and abs(m[:,2]).max()<abs(a[:,2]).max()
 z=scenario('gate',pan=0,seq=True)
 for l,h,want in [(25,53,1),(85,99,0),(114,126,1),(151,166,0),(194,225,1)]:
  assert bool(np.any(z[l:h,2]))==bool(want),(l,h,np.max(abs(z[l:h,2])))
 e1=scenario('FX',fx=True)
 assert np.any(e1[:,2]) and not np.array_equal(a,e1)
 print('PASS serial BUS, automatic sustain and gate, dry path, effect, TDM follower and silent source')
