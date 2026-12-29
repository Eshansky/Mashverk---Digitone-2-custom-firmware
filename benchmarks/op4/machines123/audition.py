"""Dry / wet lab signals rendered at the input and output of the actual SHARC code."""
from response import *
import wave,math
from candidate123 import syx,dsp,p
assert new.dsp==dsp
k=int(sys.argv[1])
if k:
 # Same 110Hz test oscillator for all filters. Separate sine and transient for the inserts.
 m=k if k<8 else 0
 ft=k if k>=8 else 0
 z=Run(new);y=[];hits=0;armed=False
 wp=sw(0x2009d400 if m==7 else 0x2009c400)
 ep=int(re.search(r'exit (0x[\da-f]+)',(p/'dspbuild.log').read_text())[1],16)
 if ft:wp,ep=0xbcf613,0xbda195
 N=72000
 t=np.arange(N)/48000
 ang=math.tau*110*t
 x=.32*np.sin(ang) if k==6 else .15*sum(np.sin(j*ang)/j for j in range(1,95))
 x*=np.minimum(1,t*150)*np.clip((1.40-t)*12,0,1)
 if k==7:x*=np.exp(-27*t)
 if k==6:x*=.25+.75*np.sin(math.pi*t/1.5)**2
 inp=x.astype('<f4').view('<u4')
 def tap(s,ins):
  global hits,armed
  if s.pc==wp:
   a=s.mem.r(Pr.BUFFERS);assert a
   for i in range(32):
    t=(hits-8)*32+i
    s.mem.w(a+i*4,int(inp[t]) if 0<=t<N else 0)
   armed=True;hits+=1
  elif s.pc==ep and armed:
   a=s.mem.r(Pr.BUFFERS)
   if hits>=9:y.extend(e.as_float([s.mem.r(a+i*4)for i in range(32)]))
   armed=False
 z.s.on_insn=tap;z.s.on_insn_pcs={wp,ep}
 for j in range(2600):
  v=[66,64,71,95,0,86,68,110] if k==6 else [76,96,16,108,1,11,36,108]
  r=max(0,min(1,(hits-8)/2000))
  pars=([64,round(127*r),85] if k==8 else [37,round(42+40*r),109] if k==9 else [39,round(30+62*math.sin(math.pi*r)),114])+[64,0,0,120,87,51,1,0,0,0,0]
  z.go(frame(j,m,ft,v=v,pars=pars,trig=j==1 or j%128==0))
  assert not z.r(G.SKIPMASK)
  if len(y)>=N:break
  if j%500==0:print(k,j,hits,flush=True)
 assert len(y)>=N,(hits,len(y))
 y=np.array(y[:N]);y[-2400:]*=np.linspace(1,0,2400)
 assert np.isfinite(y).all() and np.abs(y).max()<4 and np.abs(y).max()>.01
 print(k,hashlib.sha256(syx.read_bytes()).hexdigest(), 'peak, rms',[(float(np.max(abs(a))),float(np.mean(a*a)**.5)) for a in (x,y)])
 np.save(p/f'lab{k}.npy',[x,y])
else:
 tracks=[]
 for k in (6,7,8,9,10):
  a=np.load(p/f'lab{k}.npy')
  for r in a:
   # The example compares colour, not absolute level. Same RMS for each excerpt, with peak ceiling.
   r=r*min(.67/np.abs(r).max(),.095/np.mean(r*r)**.5)
   tracks.extend((r,np.zeros(12000)))
 with wave.open(str(p/'HW123-AB.wav'),'wb') as w:
  w.setparams((1,2,48000,0,'NONE',''))
  w.writeframes(np.round(32767*np.hstack(tracks)).astype('<i2').tobytes())
 print('mono 48 kHz 16 bit, five dry and wet pairs, 17.5 s')
