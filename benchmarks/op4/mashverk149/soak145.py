"""Two continuous and two sequenced groups, one source crossing between two.
Stock source packets, 16 active lanes, controls over interrupt mailbox."""
from groups145 import *
from timed117 import trace
def runmix():
 groups=[7,60,448,3584]
 initial(0,5,True,groups)
 for t,fl,fx in [(12,7,8),(13,6,6),(14,8,4),(15,10,7)]:
  if t<14:
   half(pat+1701*t,0);half(pat+76368+256*t,65535)
  call(env['select97'],snd(t),0,fx)
  for h,v in enumerate((45,88,67,74,0,77,68,82)):val(t,120+h,v)
  u.mem_write(snd(t)+223,bytes([fl]))
  for h,v in [(69,74),(70,0),(74,16),(71,3),(72,32),(81,4),(85,12),(86,45),(87,42),(88,36),(65,77),(76,15),(77,91),(98,11)]:
   half(snd(t)+20+2*h,v<<8)
  for L,d in enumerate((43,67,127)):
   u.mem_write(snd(t)+22+16*L,struct.pack('>8H',112<<8,2<<8,64<<8,d<<8,1<<8,0,0,72<<8))
  val(t,104,68);val(t,108,72);val(t,107,1 if t<14 else 0)
 call(rcv['twin_poll'],0)
 assert rd(SH+56)==0xf000 and rd(SH+52)==0xc000
 x=runner(local127);loads=[];hits=[];owners=bytes(u.mem_read(0x80005220,0x130))
 def tap(s,op):
  if s.pc==SITE+3:
   hits.append([np.max(abs(b.floats(x,MAIN+256*i,64)))for i in bus])
 x.s.on_insn=tap;x.s.on_insn_pcs={SITE+3}
 for j in range(1200):
  if j%93==8:cf.hit(14,locks=[(67,50<<8)],full=True,length=1)
  if j%58==3:cf.hit(15,locks=[(90,91<<8)],full=True,length=0)
  if j%120==5:cf.hit(12,flags=0x7801,locks=[(43,(30+j%70)<<8)],full=True)
  a=np.frombuffer(packet144(1,j,16),dtype='<u2').astype('>u2')
  a[1325:1341]=[i%12 for i in range(16)]
  a[108]=14400
  u.mem_write(FR136,a.tobytes());call(env['env_tick'])
  o=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  assert np.array_equal(a[17:21],o[17:21]) and np.array_equal(a[1325:1341],o[1325:1341])
  assert 19 not in o[74:90] and bytes(u.mem_read(0x80005220,0x130))==owners
  transmit(x,j);loads.append(x.go(o.astype('<u2').tobytes())*100/P)
  assert not x.r(b.G.SKIPMASK) and not x.r(b.G.BLOWN_COUNT)
  if j>6:
   assert x.r(META)==4
   if j==8:
    assert [x.r(CACHE+96*k+40) for k in range(4)]==[8,6,4,7]
    assert [x.r(CACHE+96*k+24) for k in range(4)]==[7,6,8,10]
 h=np.array(hits)
 assert len(h)==1200 and np.isfinite(h).all() and (h.max(axis=0)>1e-6).all()
 print('mixed 2+2 avg %.4f peak %.4f skips 0'%(np.mean(loads[8:]),max(loads)),h.max(axis=0))
 print('PASS 1200 frames, 16 lanes untouched, 4 BUS, 4 FLTR, 4 FX, 3 sends')
runmix()
