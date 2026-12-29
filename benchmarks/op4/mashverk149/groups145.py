from test144 import *
import testcf145 as cf
from chain145 import SUM,HOOK,RETURN,ST,STD,sw
import time
bus=(12,13,14,15)
def routing(t,mask):
 a=snd(t)
 first=next(i for i in range(12) if (1<<i)&mask)
 half(a+84,first<<11);mask^=1<<first
 lo,hi=mask&255,mask>>8
 u.mem_write(a+86,bytes([71,66,33,lo,(lo+17*hi+53)&127,hi]))
def initial(fl,fx,note,groups):
 tables();cf.prep(0xf000)
 for j,t in enumerate(bus):
  u.mem_write(snd(t)+22,bytes(198));half(snd(t)+106,64<<8);half(snd(t)+150,64<<8)
  routing(t,groups[j])
  u.mem_write(snd(t)+223,bytes([fl]))
  call(env['select97'],snd(t),0,fx)
  if fx==8:
   for k,v in enumerate((0,127,0,64,0,127,0,95)):val(t,120+k,v)
  if fx==6:
   for k,v in enumerate((66,79,99,90,0,0,91,115)):val(t,120+k,v)
  for k,v in [(66,1 if fl==4 else 49),(67,56),(68,68),(69,64),(71,0),(72,127),(73,100),(75,1),(76,0),(77,127),(80,0),(81,0),(82,127),(83,30),(84,127),(85,0),(89,64),(90,110),(91,1),(92,1)]:half(snd(t)+20+2*k,v<<8)
  if fl==7:
   for k,v in zip((69,72,74,68,66,71,67,73),(84,40,86,52,30,72,105,52)):half(snd(t)+20+2*k,v<<8)
  a=pat+1701*t
  u.mem_write(a,bytes(32));u.mem_write(pat+76368+256*t,b'\xff'*256)
  if note:
   half(a,0x681);half(pat+76368+256*t,j);u.mem_write(pat+27216+6*j,bytes([t,0,60,100,16,0]))
 half(pat+122196,16);call(rcv['twin_poll'],0)
 assert rd(SH+56)==0xf000 and rd(SH+52)==(0xf000 if note else 0)
 for lane in range(16):
  put(0x80005220+4*lane,567890)
  put(0x800052a8+4*lane,snd(lane%12))
  put(0x80005308+4*lane,lane%12)
def run(label,fl=0,fx=5,note=True,heavy=False,groups=[7,56,448,3584],extra=(),B=70,mods=False,allow=False):
 initial(fl,fx,note,groups)
 for t in bus:
  for k,v in extra:half(snd(t)+20+2*k,v<<8)
  if mods:
   for L,d in enumerate((43,67,90)):u.mem_write(snd(t)+22+16*L,struct.pack('>8H',112<<8,2<<8,64<<8,d<<8,1<<8,0,0,80<<8))
   val(t,104,90);val(t,108,50)
   if t==13:val(t,107,1)
 x=runner(local127);pre=[];post=[];master=[];loads=[];skips=[];outgoing=[];det=[];hits=[]
 def tap(s,op):
  if s.pc==SITE:pre.append(np.stack([b.floats(x,MAIN+256*k,64)for k in range(16)]))
  if s.pc==SITE+3:post.append(np.stack([b.floats(x,MAIN+256*k,64)for k in range(16)]))
  if s.pc==0x1c3082:master.append(b.floats(x,0x268438,64))
  if s.pc==HOOK:det.append([x.r(META+84),x.r(SUM)])
  if s.pc==HOOK+3:hits.append([x.r(META+84),x.r(SUM)])
 x.s.on_insn=tap;x.s.on_insn_pcs={SITE,SITE+3,0x1c3082,HOOK,HOOK+3}
 owners=bytes(u.mem_read(0x80005220,0x130))
 for j in range(B):
  if note and j in (9,42):
   for h,t in enumerate(bus):
    cf.hit(t,locks=[(90,110<<8)],full=True)
  a=np.frombuffer(packet144(6 if heavy else 1,j,16,10 if heavy else 0,0x6000 if heavy else 0),dtype='<u2').astype('>u2')
  a[1325:1341]=[i%12 for i in range(16)]
  a[108]=14400
  u.mem_write(FR136,a.tobytes());call(env['env_tick'])
  o=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  assert 19 not in o[74:90] and np.array_equal(a[17:21],o[17:21]) and np.array_equal(a[1325:1341],o[1325:1341])
  assert bytes(u.mem_read(0x80005220,0x130))==owners
  transmit(x,j)
  outgoing.append([rd(CTRL+24+96*i)for i in range(4)])
  loads.append(x.go(o.astype('<u2').tobytes())*100/P)
  skips.append(x.r(b.G.SKIPMASK)|x.r(b.G.BLOWN_COUNT))
  if j>4:assert x.r(META)==4, (j,x.r(META))
 r,p,m=np.array(pre),np.array(post),np.array(master)
 assert len(r)==len(p)==len(m)==B and np.isfinite(p).all() and np.isfinite(m).all()
 peak=np.max(abs(p[:,:,0:64]),axis=2)[:,12:]
 print(label, 'avg %.4f peak %.4f'%(np.mean(loads[8:]),max(loads)),'skips',np.count_nonzero(skips),'rms',np.round(np.mean(p[16:30,12:]**2)**.5,7),'max',round(float(peak.max()),6),'send',len(det),sum(z[0]!=0 for z in det),sum(z[0]!=0 for z in hits),flush=True)
 if not allow:assert not max(skips) and peak.max()<8
 if note:
  assert not peak[4:8].any() and peak[16:31].max()>0 and not peak[37:41].any() and peak[53:58].max()>0,(peak.max(axis=0),peak[:,0])
 return p,m,outgoing,pre
if __name__=='__main__':
 for mode in sys.argv[1:]:
  if mode=='stress':
   for gated in [True,False]:
    for groups in [[7,56,448,3584],[4095]*4,[4095^2**t for t in range(4)]]:
     run(('notes ' if gated else 'continuous ')+str(groups),10,8,gated,True,groups,allow=True)
   run('3 LFO + ENV/FOLLOW',10,8,True,True,mods=True,allow=True)
  if mode=='filters':
   ref=run('control',0,extra=[(66,0),(67,127),(68,0)])[0]
   for fl in range(11):
    p,m,o,q=run('FLTR '+str(fl),fl)
    assert np.max(abs(p[16:30,12:]-ref[16:30,12:]))>1e-7,fl
  if mode=='sends':
   ref,main,*_=run('ref')
   for k in [86,87,88,95,96,98,76,77]:
    a,r,*_=run('control '+str(k),extra=[(k,40 if k in [95,76] else 98)])
    print('diff',k,np.max(abs(r-main)),np.max(abs(a-ref)))
    if k>=95 or k<=77:assert np.max(abs(a-ref))>1e-6
    else:assert np.array_equal(a,ref)
