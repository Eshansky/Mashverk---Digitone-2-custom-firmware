from bench135 import *
from dnfw.perc import program as Pr
from dnfw.waverider import dsp as D
from kernel import sw
def response(thr,rat,atk,rel,rng,gain,n=68):
 x=setup135()
 wp=sw(0x2009c800);ep=0xbed4d3
 levels=[];hits=0
 def tap(s,ins):
  nonlocal hits
  a=s.mem.r(Pr.BUFFERS)
  if s.pc==wp:
   level=.5 if 5<=hits<34 else .001
   for k in range(32):s.mem.w(a+4*k,int(np.float32(level).view('u4')))
   hits+=1
  if s.pc==ep:levels.append(floats(x,a))
 x.s.on_insn=tap;x.s.on_insn_pcs={wp,ep}
 knobs=[thr,rat,atk,rel,0,rng,gain,127]
 for j in range(n):
  f=e.frame(j,n=1,note=57)
  f.header(148,0,18);f.header(116,0,71<<8)
  for s,v in zip(ly.slots,ly.initial):f.param(0,s,int(v*256))
  f.put(298,0x5080|((j%8)<<9)|knobs[(j+7)%8])
  setup(f,j);x.go(f.to_bytes())
  assert not x.r(G.SKIPMASK)
 assert len(levels)==hits and hits>=n-10,(hits,len(levels))
 g=np.array(levels).flatten()
 g[5*32:34*32]/=.5;g[:5*32]/=.001;g[34*32:]/=.001
 assert np.isfinite(g).all()
 db=20*np.log10(g[34*32-1])
 ratio=1+round(60*rat/127)/10
 gain_db=18*gain/127
 target=gain_db-min(max(0,20*np.log10(.5)+48-48*thr/127)*(1-1/ratio),rng*36/127)
 print('RAT',ratio,'ATK',atk,'REL',rel,'range',rng,'output dB vs expected',round(db,3),round(target,3),'first/last gain',g[160],g[-1],flush=True)
 if not atk:assert abs(db-target)<.12,(db,target)
 return g
a=response(64,64,0,0,127,0);b=response(64,64,127,0,127,0)
c1=response(64,64,0,127,127,0)
assert a[191]<b[191] and a[-1]>c1[-1] and a[1087]<a[-1]
response(64,127,0,63,16,0)
response(127,0,0,0,127,63)
print('PASS threshold, ratio, makeup, attack, release and range at controlled input')
