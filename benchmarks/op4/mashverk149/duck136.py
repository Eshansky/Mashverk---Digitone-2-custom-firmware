"""Actual KICK impulse T1 driving T2 CYCLE. Identical CYCLE on T3 as dry reference."""
from live136 import *
setup136();tables()
for i in range(16):
 put(0x800052a8+4*i,snd(i))
 put(0x80005220+4*i,int(i<3))
 u.mem_write(snd(i)+222,bytes([14 if i==0 else 18]))
call(rcv['twin_poll'],0)
assert not rd(SH+56)
call(env['select97'],snd(1),0,5)
for k,v in [(101,2),(102,4),(103,120),(104,90),(105,24),(106,0),(107,1),(108,8)]:val(1,k,v)
x=b.setup135();cap=capture(x.x)
log=[];loads=[]
for j in range(620):
 f=b.e.frame(j,n=3,trig=False,note=57)
 for k in range(3):
  f.header(148,k,14 if k==0 else 18);f.header(116,k,100<<8)
  f.header(2,k,(40 if k==0 else 57)<<8)
  if not k:f.sound(k,b.e.custom[14])
  else:
   for slot,z in zip(b.ly.slots,b.ly.initial):f.param(k,slot,int(256*z))
  f.param(k,89,64<<8);f.param(k,90,100<<8)
  if j in ([50,410] if not k else [6]):f.trigger(k,masks=(34,38))
  if j in (109,469) and not k:f.trigger(k,masks=(36,40))
 b.setup(f,j)
 for k in range(16):f.put(2650+k*2,k)
 u.mem_write(FR136,np.frombuffer(f.to_bytes(),dtype='<u2').astype('>u2').tobytes())
 call(env['env_tick'])
 out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
 loads.append(x.go(out.astype('<u2').tobytes())*.00015)
 assert not (x.r(b.G.BLOWN_COUNT)|x.r(b.G.SKIPMASK)|x.r(SM.LINK_BUF+17*4))
 rx(x,j);cap.pop()
 audio=b.floats(x,0x258f68,192).reshape(3,64)
 assert np.isfinite(audio).all()
 assert out[174]==out[320]==25600
 log.append([out[247]/256,r16(SH+8),*(audio.astype(float)**2).mean(axis=1)])
q=np.array(log)
for j,k in [(25,50),(50,120),(275,398),(410,480),(560,610)]:
 z=q[j:k]
 print(j,k,'AMP range',z[:,0].min(),z[:,0].max(),'T1 level',z[:,1].max(),'RMS T1 T2 T3',np.sqrt(z[:,2:].mean(axis=0)).round(5).tolist(),flush=True)
print('DSP avg/peak',np.mean(loads),max(loads))
assert np.all(q[25:50,0]==100)
assert np.all(q[25:50,3]==q[25:50,4])
for j in (50,410):
 assert q[j:j+70,0].min()<90 and q[j:j+70,3].sum()<q[j:j+70,4].sum()
assert q[395,0]>q[50:120,0].min()
print('PASS KICK T1 -> AMP VOL T2, T3 reference unchanged, repeated onset and recovery, no skips')
