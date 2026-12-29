from smoke import *
from pathlib import Path
from dnfw.perc import program as Pr
from dnfw.waverider import dsp as D
import re,sys
if '--trial' in sys.argv:import tmp123 as new
def sw(a):return D.L2_SW+(a-D.L2_LOAD)//2
def response(m,k,ctl=None,pars=None,signal='impulse',n=100):
 z=Run(new);y=[];hits=0;armed=False
 wp=sw(0x2009d400 if m==7 else 0x2009c400)
 ep=int(re.search(r'exit (0x[\da-f]+)',(new.p/'dspbuild.log').read_text())[1],16)
 if k:wp,ep=0xbcf613,0xbda195
 amp=.001 if k else .45
 def tap(s,ins):
  nonlocal hits,armed
  if s.pc==wp:
   a=s.mem.r(Pr.BUFFERS);assert a
   for i in range(32):
    t=hits*32+i-256
    u=amp*float(t==0) if signal=='impulse' else .6*np.sin(t*np.pi/48) if t>=0 else 0.
    s.mem.w(a+i*4,int(np.float32(u).view('u4')))
   armed=True;hits+=1
  elif s.pc==ep and armed:
   a=s.mem.r(Pr.BUFFERS)
   if hits>=9:y.extend(e.as_float([s.mem.r(a+i*4)for i in range(32)]))
   armed=False
 z.s.on_insn=tap;z.s.on_insn_pcs={wp,ep}
 for j in range(n):
  z.go(frame(j,m,k,v=ctl,pars=pars))
  assert not z.r(G.SKIPMASK)
 assert hits>=n-9 and len(y)==(hits-8)*32,(hits,len(y))
 y=np.asarray(y,dtype=np.float64)
 assert np.isfinite(y).all() and np.max(abs(y))<4
 return y
def check():
 for m,v in [(7,[0,70,0,127,1,0,0,127]),(7,[0,70,0,127,0,0,0,127]),(7,[22,70,0,127,0,0,0,127])]:
  y=response(m,0,v,n=140)
  length=752 if v[4] else 4*(12+14400*v[0]**2//16129)
  inds=np.flatnonzero(abs(y[1:])>1.e-5)+1
  print('dub',length,'samples, got',inds[:3],'dry',y[0],'wet',y[length], 'fb',y[2*length])
  assert inds[0]==length and .2<y[length]<.46 and 0<y[2*length]<y[length]
 for p in [0,62,127]:
  y=response(6,0,[p,64,54,127,0,64,45,127],signal='sine')
  a=abs(np.fft.rfft(y[-1920:]))
  print('FOLD',p,'peak',np.max(abs(y)),'rms',np.mean(y*y)**.5,'loudest harmonic',a.argmax()/20,'harmonics ratio',np.linalg.norm(a[21:])/np.linalg.norm(a))
  if p==0:u=y
  else:assert np.max(abs(y-u))>.15
 for k,a,b,c in [(8,64,0,124),(8,64,64,124),(9,127,70,127),(10,0,70,0),(10,127,70,127),(10,127,127,127)]:
  y=response(0,k,pars=[a,b,c,64,0,0,127,100,72,1,0,0,0,0],n=132)
  u=abs(np.fft.rfft(y,48000))/.001
  peak=np.where((u[1:-1]>u[2:])&(u[1:-1]>u[:-2]))[0]+1
  top=sorted(peak[np.argsort(u[peak])[::-1][:(2 if k==9 else 3)]])
  print('filter',k,(a,b,c),'peaks',top, 'gain 0,1,2,4,8k dB', np.round(20*np.log10(u[[0,1000,2000,4000,8000]]+1e-12),2))
  assert max(u)>.05
  if k==8:
   expect=[800,1150,2900] if b==0 else [280,2250,3050]
   assert np.allclose(top,expect,rtol=.05),(top,expect)
  if k==9:assert np.allclose(top[-2:],[1024,4096],rtol=.04)
  if k==10 and c==0:assert u[4000]*100<u[0] and abs(u[0]-1)<.02 and .22<u[1024]<.28
 print('SHARC impulse and waveform checks PASS')
if __name__=='__main__':check()
