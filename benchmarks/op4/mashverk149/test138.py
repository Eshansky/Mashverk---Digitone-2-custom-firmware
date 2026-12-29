"""Full candidate CF + native DSP audio, stereo pan extremes, hold and steal."""
from live136 import *
from pathlib import Path
import numpy as np
def group(n,kind=8,mix=127,thr=0,ratio=127,scf=0,fl=0,gain=0,span=127,atk=0,rel=64,frames=112):
 setup136();tables();put(SH+56,0);call(env['env_tick'])
 x=b.setup135();cap=capture(x.x)
 tracks=[0,15,3,4,8,6,7,2,9,10,11,12,13,14,5,0][:n]
 mask=sum(1<<t for t in set(tracks))
 a=(mask&254);bb=mask>>8
 u.mem_write(snd(1)+86,bytes([71,66,33,a,(a+17*bb+53)&127,bb]))
 for i in range(16):
  put(0x800052a8+4*i,snd(tracks[i]) if i<n else snd(0));put(0x80005220+4*i,int(i<n))
 poll(False)
 call(env['select97'],snd(1),0,kind)
 if kind==8:
  for j,v in enumerate([thr,ratio,atk,rel,scf,span,gain,mix]):val(1,120+j,v)
 if fl:
  u.mem_write(snd(1)+223,bytes([fl]))
  for i,v in enumerate([66,42,72,64,0,0,127,100,72,1,0,127,0,0]):half(snd(1)+20+2*(66+i),v<<8)
 hist=[];loads=[];latest=np.zeros(64);err=[];states=[];packets=[];skips=0
 for j in range(frames):
  f=b.e.frame(j,n=n,trig=False,note=57)
  b.setup(f,j)
  for k in range(16):f.put(2650+k*2,k)
  for k,t in enumerate(tracks):
   f.header(148,k,18);f.header(116,k,(75 if k%2==0 else 46)<<8)
   for slot,z in zip(b.ly.slots,b.ly.initial):f.param(k,slot,int(z*256))
   f.param(k,89,(0 if k%2 else 127)<<8)
   f.header(2,k,(51+k)<<8);f.put(2650+2*k,t)
   if j==6:f.trigger(k,masks=(34,38))
  fbuf=np.frombuffer(f.to_bytes(),dtype='<u2')
  u.mem_write(FR136,fbuf.astype('>u2').tobytes());call(env['env_tick'])
  out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  pair=np.where(out[74:90]==19)[0].tolist()
  if j>9:
   assert len(pair)==(2 if n<=14 else 0),(j,n,pair)
   assert out[22]==(mask if n<=14 else 0),(j,hex(out[22]),hex(mask))
   for t in pair:
    assert out[84+73*t+34]==(mask^1) and out[84+73*t+35]==0x4752
  loads.append(x.go(out.astype('<u2').tobytes())*.00015)
  skips|=x.r(b.G.SKIPMASK)|x.r(b.G.BLOWN_COUNT)|x.r(SM.LINK_BUF+17*4)
  rx(x,j)
  ports=[b.floats(x,0x258f68+256*i,64) for i in range(16)]
  hist.append(np.stack((ports[1].reshape(2,32),cap.pop().reshape(2,32))))
  if j>15 and len(pair)==2:
   if n>=2:err.append(abs(latest-b.floats(x,0x200eb100,64)).max())
   if kind==8 and mix:
    states.append([b.floats(x,0x200de000+256*t+88,4)[0] for t in pair])
    packets.append([hex(out[149+73*t]) for t in pair])
  latest=np.sum([ports[i] for i in sorted(set(tracks))],axis=0)
 hist=np.array(hist)
 assert np.isfinite(hist).all()
 print('group',n,'fx',kind,'mix',mix,'fl',fl,'avg/peak',np.round([np.mean(loads[25:]),max(loads)],3),'mask',hex(mask),'skips',skips,'max sum error',max(err,default=0),'GR',np.array(states[-1:]),'RMS',np.mean(hist[40:,0]**2,axis=(0,2))**.5,'packets',packets[-1:],flush=True)
 assert not skips
 if err:assert max(err)<1e-6
 if states:
  assert np.all(np.isfinite(states)) and np.max(np.abs(np.diff(states,axis=1)))<1e-6
 return hist
if __name__=='__main__':
 dry=group(4,5)
 wet=group(4)
 assert np.abs(wet[45:,0]).max()<np.abs(dry[45:,0]).max()*.5
 assert np.array_equal(dry,group(4,mix=0))
 for params in [dict(ratio=0),dict(span=0)]:
  assert np.allclose(dry,group(4,**params),atol=3e-7)
 print('PASS MIX zero exact, 1:1, range zero, stereo compression')
 for n in (2,8,14,15,16):group(n,thr=69,ratio=64,scf=35,fl=8,gain=14,span=64,atk=80)
 print('PASS L/R routing, slots incl T16, width, filter and fallback')
