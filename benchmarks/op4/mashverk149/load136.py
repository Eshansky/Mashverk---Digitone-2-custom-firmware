from live136 import *
def load136(n,wid=64,fl=0,follow=0):
 setup136();tables();put(SH+56,0);call(env['env_tick'])
 x=b.setup135();cap=capture(x.x)
 for i in range(16):
  put(0x800052a8+4*i,snd(0));put(0x80005220+4*i,int(i<n))
 poll(False)
 call(env['select97'],snd(1),0,5)
 half(snd(1)+20+2*43,wid<<8)
 val(1,107,follow);val(1,104,90)
 for k,v in [(101,0),(102,0),(103,63),(105,0),(106,0),(108,0 if follow else 64)]:val(1,k,v)
 if fl:
  u.mem_write(snd(1)+223,bytes([fl]))
  for i,v in enumerate([66,42,72,64,0,0,127,100,72,1,0,127,0,0]):half(snd(1)+20+2*(66+i),v<<8)
 loads=[];hist=[];pairs=set();drops=0
 for j in range(84):
  f=b.e.frame(j,n=n,trig=False,note=57)
  b.setup(f,j)
  for k in range(16):f.put(2650+k*2,k)
  for k in range(n):
   f.header(148,k,18);f.header(116,k,(100 if n==1 else 60)<<8)
   for slot,z in zip(b.ly.slots,b.ly.initial):f.param(k,slot,int(z*256))
   f.param(k,89,(0 if k%2 else 127)<<8)
   f.header(2,k,(57+k)<<8);f.put(2650+2*k,0)
   if j==6:f.trigger(k,masks=(34,38))
  fbuf=np.frombuffer(f.to_bytes(),dtype='<u2')
  u.mem_write(FR136,fbuf.astype('>u2').tobytes());call(env['env_tick'])
  out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  pair=np.where(out[74:90]==19)[0]
  if j>9:
   assert not any(i<n for i in pair)
   assert len(pair)==(2 if n<=14 else 0),(j,n,pair)
   assert (out[22]&1)==int(n<=14)
   pairs.add(tuple(int(k) for k in pair))
  loads.append(x.go(out.astype('<u2').tobytes())*.00015)
  drops|=x.r(b.G.SKIPMASK)|x.r(b.G.BLOWN_COUNT)|x.r(SM.LINK_BUF+17*4)
  rx(x,j)
  hist.append(np.stack((b.floats(x,0x258f68,64).reshape(2,32),b.floats(x,0x258f68+256,64).reshape(2,32),cap.pop().reshape(2,32))))
 audio=np.stack(hist).astype(float)[35:];assert np.isfinite(audio).all()
 print(n,'voices / WIDTH',wid,'fltr',fl,'follower',follow,'pair',pairs,'avg max peak',np.round([np.mean(loads[25:]),max(loads[25:]),max(loads)],3),'skip',hex(drops),'peaks',np.max(abs(audio),axis=(0,3)).round(5).tolist(),flush=True)
 assert not drops and np.any(audio[:,2])
 return audio
if __name__=='__main__':
 a=load136(1,0);z=load136(1,64);w=load136(1,127)
 assert np.max(abs(a[:,1,0]-a[:,1,1]))<1e-6
 assert np.max(abs(z[:,1,0]))<1e-6 and np.any(w[:,1,0])
 q=load136(2,64)
 assert np.all(np.max(abs(q[:,1]),axis=(0,2))>0) and abs(np.corrcoef(q[:,1].transpose(1,0,2).reshape(2,-1))[0,1])<.9
 h=load136(1,64,8)
 assert np.any(h[:,1]) and not np.array_equal(h[:,1],z[:,1])
 for k in [8,14,15,16]:load136(k,64,0,1)
 print('PASS stereo width, different L/R signals, filter and DSP capacity fallback')
