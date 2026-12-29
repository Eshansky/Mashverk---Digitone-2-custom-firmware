"""Drive the packaged voice and return paths in the local ColdFire + SHARC pair."""
from test144 import *
HOOK=0x1c1b54
fxinput=(0x25af68,0x25b268,0x25b568)
# Restore identical ISR state before each A/B. In particular, the DJ
# filter sends a different group of four voice slots on alternating IRQs.
cold=[(a,bytes(u.mem_read(a,l))) for a,l in [(0x46800000,0x100000),(0x46ac0000,0x20000),
 (0x80000000,0x100000),(k136,0x6000),(pat,0x20000),(0x4e6df000,0x3000)]]
def fresh():
 for addr,data in cold:u.mem_write(addr,data)
def run(m,mask,perf=(0,0,127,127),n=1,frames=65,base=(0,0,0),ret=(0,0,0),src=1,muted=0,ctl=None):
 fresh();setup136();tables();put(SH+56,0);call(env['env_tick'])
 x=runner(local127);tracks=[0]*n
 for t in range(1,5):
  u.mem_write(snd(t)+222,bytes([19 if t<=m else 18,0]))
  if t<=m:
   a,bb=src&254,src>>8
   u.mem_write(snd(t)+86,bytes([71,66,33,a,(a+17*bb+53)&127,bb]))
   for k,v in [(67,127),(68,0),(66,0),(89,64),(90,110),*enumerate(ret,86)]:half(snd(t)+20+k*2,v<<8)
   call(env['select97'],snd(t),0,5)
  u.mem_write(pat+1701*t,bytes(32));u.mem_write(pat+76368+256*t,b'\xff'*256)
 for i in range(16):
  put(0x800052a8+4*i,snd(0) if i<n else 0);put(0x80005220+4*i,int(i<n))
  put(0x80005308+4*i,0 if i<n else 0xffffffff)
 half(pat+122196,16)
 put(0x80005218,muted,0)
 call(rcv['twin_poll'],0)
 assert rd(SH+56)==(2<<m)-2,hex(rd(SH+56))
 rows=[];wet=[];cpus=[];params=[];order=[]
 def tap(s,op):
  if j==10:order.append(hex(s.pc))
  if s.pc==SITE:rows.append([b.floats(x,MAIN,64)])
  if s.pc==SITE+3:rows[-1].extend([b.floats(x,MAIN+256*k,64) for k in [0,1]])
  if s.pc==HOOK+3:wet.append([b.floats(x,a,64) for a in fxinput])
  if s.pc==0x1c3082:rows[-1].append(b.floats(x,0x268438,64))
 x.s.on_insn=tap;x.s.on_insn_pcs={SITE,SITE+3,HOOK+3,0x1c3082}
 for j in range(frames):
  f=np.frombuffer(packet144(18,j,n),dtype='<u2').astype('>u2')
  for i in range(n):f[84+73*i+86:84+73*i+89]=[v*256 for v in base]
  f[1325:1325+n]=tracks
  if ctl:mask,perf=ctl(j)
  put(sysym['live77'],1,mask,0,0,0,*[v&0xffffffff for v in perf],0,0,0,4)
  u.mem_write(FR136,f.tobytes());call(env['env_tick']);call(env['transport77'])
  out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  transmit(x,j)
  cpus.append(x.go(out.astype('<u2').tobytes())*100/P)
  assert not(x.r(b.G.SKIPMASK)|x.r(b.G.BLOWN_COUNT))
  params.append([int(out[170])>>8,int(out[171])>>8,*[rd(CTRL+8+4*k)&127 for k in (19,20,21)]])
  if j>5:assert x.r(META)==m
 a=np.array([r[:3]+w+r[3:] for r,w in zip(rows,wet,strict=True)],dtype=float)
 assert np.isfinite(a).all()
 print(m,hex(mask),perf,'params',params[-1],'peak',abs(a[32:]).max(axis=(0,2)).round(5),'rms',np.sqrt(np.mean(a[32:]**2,axis=(0,2))).round(5),'load',round(max(cpus),2),order)
 return a,np.array(params),np.array(cpus)
