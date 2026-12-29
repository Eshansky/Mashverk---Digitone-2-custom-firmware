from profile143 import *
from synth143 import P,sw
import struct,math
rate=48000
def fp(x):return struct.unpack('<I',struct.pack('<f',x))[0]
def run_acid(fw,freq=127,amp=.24):
 x=Run(fw);n=15
 sig=[[] for _ in range(n)]
 ctrl=[(dr,r) for r in [0,86,127] for dr in [0,32,64,96,127]]
 pc=sw(0x2009ec00);end=0xbda195;state={};bufs={}
 sine=[fp(amp*math.sin(i*math.tau/128)) for i in range(128)]
 def hook(s,ins):
  lane=int(s.px.R[9])
  if lane>=n:return
  if s.pc==pc and s.px.R[4]==10:
   a=s.mem.r(P.BUFFERS+4*lane);bufs[lane]=a
   for i in range(32):s.mem.w(a+i*4,sine[(b%4)*32+i])
   state[lane]=s.I[3]
  elif s.pc==end and lane in bufs:
   sig[lane].append(floats(x,bufs.pop(lane)))
 x.s.on_insn=hook;x.s.on_insn_pcs={pc,end}
 for b in range(112):
  j=min(b,63)
  f=e.frame(j,n=n,note=57,trig=False)
  for l,(d,res) in enumerate(ctrl):
   f.header(FR.MACHINE,l,21);f.header(FR.FILTER,l,10)
   for k,v in zip(dr.slots[:8],df[21]):f.param(l,k,v*256)
   for i,v in enumerate([d,freq,res,64,0,0,127,100,72,1,0,127,0,0]):f.param(l,66+i,round(v*256))
   if b==1:f.trigger(l,masks=(34,38))
  x.go(setup(f,j).to_bytes())
  assert not x.r(G.SKIPMASK)
  if b==2:print('hook',hex(pc),len(state),[len(a)for a in sig]);assert len(state)==n
 print('375 Hz sine; FREQ',freq,'amp',amp,'DRV RES   smooth  drive   makeup   rms(db)   thd(%)   peak')
 for i,(d,res) in enumerate(ctrl):
  q=np.concatenate(sig[i][-64:]).astype(float)
  assert len(q)==2048
  v=floats(x,state[i])
  a=np.abs(np.fft.rfft(q))
  thd=100*np.linalg.norm(a[32::16])/a[16]
  print('%3d %3d %7.2f %7.3f %7.3f %7.2f %8.3f %6.4f'%(d,res,v[12],v[27],v[28],20*np.log10(np.sqrt(np.mean(q*q))),thd,abs(q).max()),flush=True)
  assert abs(v[12]-d)<.005 and abs(v[27]-1-d*7/127)<.005
if __name__=='__main__':
 print('HW143',sha256(local127.dsp).hexdigest())
 for fq,amp in [(127,.24),(127,.7),(14*math.log2(375/32),.24)]:run_acid(local127,fq,amp)
