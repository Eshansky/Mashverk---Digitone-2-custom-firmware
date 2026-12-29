from live136 import *
from bus144 import STATE,META,MAIN,STAGE,SITE,CACHE,GR
from bench144 import packet144,runner,local127,P
import sys
CTRL=0x4689f200
def transmit(x,j,fault=False):
 h=j&1
 rx(x,j)
 out=np.frombuffer(u.mem_read(0x4e6e0100+2048*h,2048),dtype='>u4')
 if fault:out=out.copy();out[10]^=1
 for pg in (0,1):
  for k in range(8,224):
   if k&8:x.mem.w(SM.TDM_RX+pg*2048+k*4,(int(out[k])<<(8 if j&2 else 0))&0xffffffff)
 return hex(int(out[8]))
def sample(n=16,fx=5,frames=40,dry=False,debug=False,fl=0,pressure=0,multi=1):
 setup136();tables();put(SH+56,0);call(env['env_tick'])
 tracks=list(range(0,4))*4;tracks=[z if not z else z+4 for z in tracks][:n]
 x=runner(local127)
 for t in range(1,5):
  if t<=multi:
   u.mem_write(snd(t)+222,bytes([19,fl]))
   a,bb=224,0
   u.mem_write(snd(t)+86,bytes([71,66,33,a,(a+17*bb+53)&127,bb]))
   for k,v in [(67,70 if fl else 127),(68,90 if fl else 0),(66,0),(89,64),(90,110)]:half(snd(t)+20+k*2,v<<8)
   call(env['select97'],snd(t),0,fx)
   if fx in (2,3,4,6,7,8):
    for j,v in enumerate([0,127,0,64,0,127,0,100] if fx==8 else [4,61,76,52,0,77,97,79]):val(t,120+j,v)
   if fx==1:
    val(t,120,80);val(t,121,72)
 for i in range(16):
  put(0x800052a8+4*i,snd(tracks[i]) if i<n else snd(0));put(0x80005220+4*i,int(i<n))
 half(pat+122196,16)
 for t in range(1,5):
  u.mem_write(pat+1701*t,bytes(32));u.mem_write(pat+76368+256*t,b'\xff'*256)
 call(rcv['twin_poll'],0)
 assert rd(SH+56)==(2<<multi)-2,hex(rd(SH+56))
 before=[];after=[];ref=[];cpu=[];skips=[];main=[]
 def capture(s,op):
  if s.pc==SITE:
   before.append(np.stack([b.floats(x,MAIN+256*z,64)for z in (0,5,6,7)]).sum(axis=0))
  if s.pc==SITE+3:
   after.append(np.stack([b.floats(x,MAIN+256*z,64)for z in (0,5,6,7)]))
   ref.append(np.stack([b.floats(x,MAIN+256*z,64)for z in range(1,1+multi)]))
  if s.pc==0x1c3082:main.append(b.floats(x,0x268438,64))
  if s.pc==0xbe0000 and j>12:s.icount+=pressure
 x.s.on_insn=capture;x.s.on_insn_pcs={SITE,SITE+3,0x1c3082,0xbe0000}
 for j in range(frames):
  fbuf=np.frombuffer(packet144(18,j,n),dtype='<u2').astype('>u2')
  fbuf[1325:1325+n]=tracks
  u.mem_write(FR136,fbuf.tobytes());call(env['env_tick'])
  out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  assert 19 not in out[74:90] and not out[22],(j,out[74:90],out[22])
  tag=transmit(x,j,j in (12,13))
  cpu.append(x.go(out.astype('<u2').tobytes())*100/P)
  skips.append(x.r(b.G.SKIPMASK)|x.r(b.G.BLOWN_COUNT))
  if debug and j<6:
   print('frame',j,tag,rd(CTRL+404),[rd(CTRL+4*k) for k in range(14)],'DSP',[x.r(META+4*k)for k in range(5)],'cache',[x.r(CACHE+4*k)for k in range(13)],flush=True)
  if j>5:assert x.r(META)==multi,(j,tag,x.r(META),rd(CTRL+4))
 a=np.array(ref);r=np.array(before);q=np.array(main)
 err=abs(a-r[:,None,:]).max(axis=(0,2))
 print('n',n,'groups',multi,'fx',fx,'fl',fl,'pressure',pressure,'cost',np.round([np.mean(cpu[10:]),max(cpu)],3),'skips',max(skips),'source',abs(np.array(after)[6:]).max(),'output',np.round(abs(a).max(axis=(0,2)),6),'master',abs(q).max(),'delta',err,'gr',x.r(GR+4),'cs',[x.r(STAGE+240+256*k)for k in [0,1]],flush=True)
 assert np.isfinite(a).all() and np.isfinite(q).all() and len(a)==len(q)==len(r)==frames
 assert abs(np.array(after)[6:]).max()==0 and abs(r).max()>0 and abs(q).max()>0 and abs(a).max()<10
 if fx==5 and not fl:assert err.max()<1e-6
 if fx in (2,4,6,7,8):assert err.min()>1e-5
 if not pressure:assert not max(skips)
if __name__=='__main__':
 for f in map(int,sys.argv[1:]):sample(fx=f,debug=f==5)
